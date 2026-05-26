"""
Pytest test cases for world_population_monitor.py
"""

from unittest.mock import MagicMock
from world_population_monitor import get_population_count


def test_get_population_count():
    """
    Verify population count extraction.
    """

    mock_driver = MagicMock()

    mock_element = MagicMock()
    mock_element.text = "8,123,456,789"

    mock_driver.find_element.return_value = mock_element

    result = get_population_count(mock_driver)

    assert result == "8,123,456,789"