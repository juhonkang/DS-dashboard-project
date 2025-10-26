"""
API Documentation generator for the Employee Events Dashboard
"""
from typing import Dict, Any

def get_api_documentation() -> Dict[str, Any]:
    """
    Generate OpenAPI-compliant documentation

    Returns:
        OpenAPI specification dictionary
    """
    return {
        "openapi": "3.0.0",
        "info": {
            "title": "Employee Events Dashboard API",
            "description": "API for accessing employee and team event data with predictive analytics",
            "version": "1.0.0",
            "contact": {
                "name": "Quincy",
                "email": "support@example.com"
            },
            "license": {
                "name": "MIT",
                "url": "https://opensource.org/licenses/MIT"
            }
        },
        "servers": [
            {
                "url": "http://127.0.0.1:5001",
                "description": "Development server"
            }
        ],
        "paths": {
            "/": {
                "get": {
                    "summary": "Get default dashboard view",
                    "description": "Returns the dashboard for the first employee (ID=1)",
                    "responses": {
                        "200": {
                            "description": "Successful response with HTML dashboard",
                            "content": {
                                "text/html": {
                                    "schema": {
                                        "type": "string"
                                    }
                                }
                            }
                        }
                    },
                    "tags": ["Dashboard"]
                }
            },
            "/employee/{employee_id}": {
                "get": {
                    "summary": "Get employee dashboard",
                    "description": "Returns the dashboard for a specific employee",
                    "parameters": [
                        {
                            "name": "employee_id",
                            "in": "path",
                            "required": True,
                            "description": "The ID of the employee",
                            "schema": {
                                "type": "string"
                            }
                        }
                    ],
                    "responses": {
                        "200": {
                            "description": "Successful response with HTML dashboard",
                            "content": {
                                "text/html": {
                                    "schema": {
                                        "type": "string"
                                    }
                                }
                            }
                        },
                        "404": {
                            "description": "Employee not found"
                        }
                    },
                    "tags": ["Dashboard"]
                }
            },
            "/team/{team_id}": {
                "get": {
                    "summary": "Get team dashboard",
                    "description": "Returns the dashboard for a specific team",
                    "parameters": [
                        {
                            "name": "team_id",
                            "in": "path",
                            "required": True,
                            "description": "The ID of the team",
                            "schema": {
                                "type": "string"
                            }
                        }
                    ],
                    "responses": {
                        "200": {
                            "description": "Successful response with HTML dashboard",
                            "content": {
                                "text/html": {
                                    "schema": {
                                        "type": "string"
                                    }
                                }
                            }
                        },
                        "404": {
                            "description": "Team not found"
                        }
                    },
                    "tags": ["Dashboard"]
                }
            },
            "/update_dropdown": {
                "get": {
                    "summary": "Update dropdown component",
                    "description": "Returns updated dropdown options based on profile type",
                    "parameters": [
                        {
                            "name": "profile_type",
                            "in": "query",
                            "required": True,
                            "description": "Type of profile (Employee or Team)",
                            "schema": {
                                "type": "string",
                                "enum": ["Employee", "Team"]
                            }
                        }
                    ],
                    "responses": {
                        "200": {
                            "description": "Updated dropdown HTML"
                        }
                    },
                    "tags": ["Components"]
                }
            },
            "/update_data": {
                "post": {
                    "summary": "Update dashboard data",
                    "description": "Redirects to the appropriate dashboard based on form submission",
                    "requestBody": {
                        "required": True,
                        "content": {
                            "application/x-www-form-urlencoded": {
                                "schema": {
                                    "type": "object",
                                    "properties": {
                                        "profile_type": {
                                            "type": "string",
                                            "enum": ["Employee", "Team"]
                                        },
                                        "user-selection": {
                                            "type": "string",
                                            "description": "Selected entity ID"
                                        }
                                    },
                                    "required": ["profile_type", "user-selection"]
                                }
                            }
                        }
                    },
                    "responses": {
                        "303": {
                            "description": "Redirect to selected dashboard"
                        }
                    },
                    "tags": ["Components"]
                }
            },
            "/api/health": {
                "get": {
                    "summary": "Health check endpoint",
                    "description": "Returns the health status of the application",
                    "responses": {
                        "200": {
                            "description": "Service is healthy",
                            "content": {
                                "application/json": {
                                    "schema": {
                                        "type": "object",
                                        "properties": {
                                            "status": {
                                                "type": "string",
                                                "example": "healthy"
                                            },
                                            "version": {
                                                "type": "string",
                                                "example": "1.0.0"
                                            }
                                        }
                                    }
                                }
                            }
                        }
                    },
                    "tags": ["System"]
                }
            }
        },
        "tags": [
            {
                "name": "Dashboard",
                "description": "Dashboard views for employees and teams"
            },
            {
                "name": "Components",
                "description": "Interactive dashboard components"
            },
            {
                "name": "System",
                "description": "System utilities and health checks"
            }
        ]
    }

def get_html_documentation() -> str:
    """
    Generate HTML documentation page

    Returns:
        HTML string with API documentation
    """
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Employee Events Dashboard - API Documentation</title>
        <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/swagger-ui-dist@5/swagger-ui.css">
    </head>
    <body>
        <div id="swagger-ui"></div>
        <script src="https://cdn.jsdelivr.net/npm/swagger-ui-dist@5/swagger-ui-bundle.js"></script>
        <script>
            window.onload = function() {
                window.ui = SwaggerUIBundle({
                    url: '/api/openapi.json',
                    dom_id: '#swagger-ui',
                });
            };
        </script>
    </body>
    </html>
    """
