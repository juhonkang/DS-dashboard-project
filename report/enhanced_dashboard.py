"""
Enhanced dashboard utilities and additional features
"""
from fasthtml.common import Div, Button, Script, Style
from typing import Optional, Dict, Any
import json

def create_export_button(entity_id: int, entity_type: str) -> Div:
    """
    Create an export button for dashboard data

    Args:
        entity_id: Entity ID
        entity_type: Type of entity (employee or team)

    Returns:
        FastHTML Div component with export button
    """
    return Div(
        Button(
            "Export Data",
            onclick=f"exportData({entity_id}, '{entity_type}')",
            cls="export-btn"
        ),
        Script("""
            function exportData(id, type) {
                const data = {
                    entity_id: id,
                    entity_type: type,
                    timestamp: new Date().toISOString()
                };
                const blob = new Blob([JSON.stringify(data, null, 2)], {type: 'application/json'});
                const url = URL.createObjectURL(blob);
                const a = document.createElement('a');
                a.href = url;
                a.download = `${type}_${id}_export.json`;
                a.click();
            }
        """),
        cls="export-container"
    )

def create_refresh_button() -> Div:
    """
    Create a refresh button for the dashboard

    Returns:
        FastHTML Div component with refresh button
    """
    return Div(
        Button(
            "Refresh",
            onclick="location.reload()",
            cls="refresh-btn"
        ),
        cls="refresh-container"
    )

def create_date_range_filter() -> Div:
    """
    Create date range filter component

    Returns:
        FastHTML Div component with date range filter
    """
    return Div(
        Div(
            "From: ",
            "<input type='date' id='date-from' class='date-input'>",
            "To: ",
            "<input type='date' id='date-to' class='date-input'>",
            Button("Apply", onclick="applyDateFilter()", cls="filter-btn"),
            cls="date-filter-controls"
        ),
        Script("""
            function applyDateFilter() {
                const dateFrom = document.getElementById('date-from').value;
                const dateTo = document.getElementById('date-to').value;
                console.log('Filtering from', dateFrom, 'to', dateTo);
                // Additional filtering logic can be implemented here
            }
        """),
        cls="date-filter-container"
    )

def create_enhanced_styles() -> Style:
    """
    Create enhanced CSS styles for dashboard

    Returns:
        FastHTML Style component
    """
    return Style("""
        .export-container, .refresh-container {
            margin: 10px 0;
            display: inline-block;
        }

        .export-btn, .refresh-btn, .filter-btn {
            background-color: #4CAF50;
            border: none;
            color: white;
            padding: 10px 20px;
            text-align: center;
            text-decoration: none;
            display: inline-block;
            font-size: 14px;
            margin: 4px 2px;
            cursor: pointer;
            border-radius: 4px;
            transition: background-color 0.3s;
        }

        .export-btn:hover, .refresh-btn:hover, .filter-btn:hover {
            background-color: #45a049;
        }

        .date-filter-container {
            margin: 15px 0;
            padding: 10px;
            background-color: #f5f5f5;
            border-radius: 4px;
        }

        .date-input {
            margin: 0 10px;
            padding: 5px;
            border: 1px solid #ddd;
            border-radius: 4px;
        }

        .stats-card {
            background-color: white;
            border-radius: 8px;
            padding: 20px;
            margin: 10px 0;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }

        .stats-card h3 {
            margin-top: 0;
            color: #333;
        }

        .stats-value {
            font-size: 24px;
            font-weight: bold;
            color: #4CAF50;
        }

        .loading-spinner {
            border: 4px solid #f3f3f3;
            border-top: 4px solid #4CAF50;
            border-radius: 50%;
            width: 40px;
            height: 40px;
            animation: spin 1s linear infinite;
            margin: 20px auto;
        }

        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }

        .alert {
            padding: 15px;
            margin: 10px 0;
            border-radius: 4px;
        }

        .alert-info {
            background-color: #d1ecf1;
            color: #0c5460;
            border: 1px solid #bee5eb;
        }

        .alert-success {
            background-color: #d4edda;
            color: #155724;
            border: 1px solid #c3e6cb;
        }

        .alert-warning {
            background-color: #fff3cd;
            color: #856404;
            border: 1px solid #ffeaa7;
        }
    """)

def create_stats_card(title: str, value: Any, description: Optional[str] = None) -> Div:
    """
    Create a statistics card component

    Args:
        title: Card title
        value: Statistical value to display
        description: Optional description

    Returns:
        FastHTML Div component
    """
    content = [
        "<h3>" + title + "</h3>",
        "<div class='stats-value'>" + str(value) + "</div>"
    ]

    if description:
        content.append("<p>" + description + "</p>")

    return Div(*content, cls="stats-card")

def create_loading_indicator() -> Div:
    """
    Create a loading spinner

    Returns:
        FastHTML Div component
    """
    return Div(
        Div(cls="loading-spinner"),
        "<p>Loading...</p>",
        cls="loading-container",
        style="text-align: center;"
    )

def create_alert(message: str, alert_type: str = "info") -> Div:
    """
    Create an alert message

    Args:
        message: Alert message
        alert_type: Type of alert (info, success, warning)

    Returns:
        FastHTML Div component
    """
    return Div(message, cls=f"alert alert-{alert_type}")
