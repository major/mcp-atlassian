"""Utility functions for Jira module."""

import logging
from typing import Any

logger = logging.getLogger("mcp-jira")


def validate_dict_response(result: Any, api_method: str) -> dict:
    """Validate that an API response is a dictionary.

    Args:
        result: The API response to validate
        api_method: Name of the API method for error messages

    Returns:
        The result as a dict

    Raises:
        TypeError: If result is not a dictionary
    """
    if not isinstance(result, dict):
        msg = f"Unexpected return value type from `{api_method}`: {type(result)}"
        logger.error(msg)
        raise TypeError(msg)
    return result


def validate_list_response(result: Any, api_method: str) -> list:
    """Validate that an API response is a list.

    Args:
        result: The API response to validate
        api_method: Name of the API method for error messages

    Returns:
        The result as a list

    Raises:
        TypeError: If result is not a list
    """
    if not isinstance(result, list):
        msg = f"Unexpected return value type from `{api_method}`: {type(result)}"
        logger.error(msg)
        raise TypeError(msg)
    return result


def extract_user_display_name(user_dict: dict[str, Any] | None) -> str:
    """Extract display name from a user dictionary.

    Args:
        user_dict: User dictionary from Jira API (may be None)

    Returns:
        The display name, falling back to 'name' field or 'Unknown'
    """
    if not user_dict:
        return "Unknown"
    return user_dict.get("displayName", "") or user_dict.get("name", "") or "Unknown"
