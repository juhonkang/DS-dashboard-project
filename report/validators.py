"""
Data validation utilities for the Employee Events Dashboard
"""
from typing import Any, Optional
import pandas as pd
from report.error_handlers import DataValidationError
from report.logging_config import logger

class DataValidator:
    """Validates data inputs for dashboard components"""

    @staticmethod
    def validate_entity_id(entity_id: Any) -> int:
        """
        Validate and convert entity ID to integer

        Args:
            entity_id: Entity ID to validate

        Returns:
            Validated integer entity ID

        Raises:
            DataValidationError: If validation fails
        """
        if entity_id is None:
            raise DataValidationError("Entity ID cannot be None")

        try:
            id_value = int(entity_id)
            if id_value <= 0:
                raise DataValidationError(f"Entity ID must be positive, got {id_value}")
            return id_value
        except (ValueError, TypeError) as e:
            raise DataValidationError(f"Invalid entity ID format: {entity_id}") from e

    @staticmethod
    def validate_dataframe(df: pd.DataFrame, required_columns: Optional[list] = None) -> pd.DataFrame:
        """
        Validate pandas DataFrame

        Args:
            df: DataFrame to validate
            required_columns: List of required column names

        Returns:
            Validated DataFrame

        Raises:
            DataValidationError: If validation fails
        """
        if df is None or not isinstance(df, pd.DataFrame):
            raise DataValidationError("Expected pandas DataFrame")

        if df.empty:
            logger.warning("Received empty DataFrame")
            return df

        if required_columns:
            missing_cols = set(required_columns) - set(df.columns)
            if missing_cols:
                raise DataValidationError(f"Missing required columns: {missing_cols}")

        return df

    @staticmethod
    def validate_model_data(data: Any) -> Any:
        """
        Validate data for model predictions

        Args:
            data: Data to validate

        Returns:
            Validated data

        Raises:
            DataValidationError: If validation fails
        """
        if data is None:
            raise DataValidationError("Model data cannot be None")

        if hasattr(data, 'shape'):
            if data.shape[0] == 0:
                raise DataValidationError("Model data cannot be empty")

        return data

    @staticmethod
    def validate_profile_type(profile_type: str) -> str:
        """
        Validate profile type parameter

        Args:
            profile_type: Profile type to validate

        Returns:
            Validated profile type

        Raises:
            DataValidationError: If validation fails
        """
        valid_types = ['Employee', 'Team']
        if profile_type not in valid_types:
            raise DataValidationError(
                f"Invalid profile type: {profile_type}. Must be one of {valid_types}"
            )
        return profile_type
