from unittest.mock import Mock, patch

import pytest
import requests

from src.github_client import get_repositories


@patch("src.github_client.requests.get")
def test_get_repositories_success(mock_get):
    mock_response = Mock()

    mock_response.json.return_value = [
        {
            "name": "django_shop",
            "description": "Practice project",
            "stargazers_count": 2,
            "forks_count": 1,
            "language": "Python",
            "updated_at": "2026-12-01T10:00:00Z"
        }
    ]

    mock_get.return_value = mock_response

    result = get_repositories("nasimnb")

    assert len(result) == 1
    assert result[0]["name"] == "django_shop"

    mock_get.assert_called_once_with(
        "https://api.github.com/users/nasimnb/repos",
        timeout = 15
    )


@patch("src.github_client.requests.get")
def test_get_repositories_not_found(mock_get):
    mock_response = Mock()
    mock_response.status_code = 404

    mock_get.return_value = mock_response

    mock_response.raise_for_status.side_effect = (
        requests.exceptions.HTTPError(
            response = mock_response
        )
    )

    with pytest.raises(requests.exceptions.HTTPError):
        get_repositories("unkown_user")