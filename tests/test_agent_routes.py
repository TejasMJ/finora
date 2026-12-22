
from unittest.mock import patch

from app import create_app


def setup_test_app():
    app = create_app()
    app.config["TESTING"] = True
    return app


def test_agent_page_loads():
    app = setup_test_app()
    client = app.test_client()

    response = client.get("/agent")

    assert response.status_code == 200
    assert b"Meet Finora Agent." in response.data
    assert b"Financial Decision Assistant" in response.data


@patch("app.routes.run_decision_agent")
@patch("app.routes.load_financial_data")
def test_agent_submits_question(mock_load_data, mock_agent):
    app = setup_test_app()
    client = app.test_client()

    mock_load_data.return_value = object()
    mock_agent.return_value = (
        "## Financial Analysis\n"
        "The Government segment generates the highest profit."
    )

    response = client.post(
        "/agent",
        data={
            "question": "Which segment generates the highest profit?"
        }
    )

    assert response.status_code == 200
    assert b"Which segment generates the highest profit?" in response.data
    assert b"Government segment" in response.data

    mock_load_data.assert_called_once()
    mock_agent.assert_called_once()


@patch("app.routes.run_decision_agent")
@patch("app.routes.load_financial_data")
def test_agent_handles_agent_error(mock_load_data, mock_agent):
    app = setup_test_app()
    client = app.test_client()

    mock_load_data.return_value = object()
    mock_agent.side_effect = RuntimeError("Agent service unavailable")

    response = client.post(
        "/agent",
        data={
            "question": "Analyze financial performance."
        }
    )

    assert response.status_code == 200
    assert b"Unable to complete the analysis." in response.data
    assert b"Agent service unavailable" in response.data


def test_agent_rejects_empty_question():
    app = setup_test_app()
    client = app.test_client()

    response = client.post(
        "/agent",
        data={"question": ""}
    )

    assert response.status_code == 200
    assert b"Please enter a financial question." in response.data
