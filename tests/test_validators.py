"""
Unit tests for data validators
"""
import pytest
import pandas as pd
from report.validators import DataValidator
from report.error_handlers import DataValidationError

class TestDataValidator:
    """Test suite for DataValidator class"""

    def test_validate_entity_id_valid(self):
        """Test validation of valid entity IDs"""
        assert DataValidator.validate_entity_id(1) == 1
        assert DataValidator.validate_entity_id("5") == 5
        assert DataValidator.validate_entity_id(100) == 100

    def test_validate_entity_id_none(self):
        """Test validation fails for None"""
        with pytest.raises(DataValidationError, match="cannot be None"):
            DataValidator.validate_entity_id(None)

    def test_validate_entity_id_invalid_type(self):
        """Test validation fails for invalid types"""
        with pytest.raises(DataValidationError, match="Invalid entity ID format"):
            DataValidator.validate_entity_id("abc")

    def test_validate_entity_id_negative(self):
        """Test validation fails for negative IDs"""
        with pytest.raises(DataValidationError, match="must be positive"):
            DataValidator.validate_entity_id(-1)

    def test_validate_entity_id_zero(self):
        """Test validation fails for zero"""
        with pytest.raises(DataValidationError, match="must be positive"):
            DataValidator.validate_entity_id(0)

    def test_validate_dataframe_valid(self):
        """Test validation of valid DataFrame"""
        df = pd.DataFrame({'a': [1, 2], 'b': [3, 4]})
        result = DataValidator.validate_dataframe(df)
        assert isinstance(result, pd.DataFrame)

    def test_validate_dataframe_empty(self):
        """Test validation of empty DataFrame"""
        df = pd.DataFrame()
        result = DataValidator.validate_dataframe(df)
        assert result.empty

    def test_validate_dataframe_none(self):
        """Test validation fails for None"""
        with pytest.raises(DataValidationError, match="Expected pandas DataFrame"):
            DataValidator.validate_dataframe(None)

    def test_validate_dataframe_required_columns(self):
        """Test validation with required columns"""
        df = pd.DataFrame({'a': [1, 2], 'b': [3, 4]})
        result = DataValidator.validate_dataframe(df, required_columns=['a', 'b'])
        assert isinstance(result, pd.DataFrame)

    def test_validate_dataframe_missing_columns(self):
        """Test validation fails for missing required columns"""
        df = pd.DataFrame({'a': [1, 2]})
        with pytest.raises(DataValidationError, match="Missing required columns"):
            DataValidator.validate_dataframe(df, required_columns=['a', 'b', 'c'])

    def test_validate_model_data_valid(self):
        """Test validation of valid model data"""
        data = [[1, 2, 3], [4, 5, 6]]
        result = DataValidator.validate_model_data(data)
        assert result == data

    def test_validate_model_data_none(self):
        """Test validation fails for None"""
        with pytest.raises(DataValidationError, match="cannot be None"):
            DataValidator.validate_model_data(None)

    def test_validate_profile_type_valid(self):
        """Test validation of valid profile types"""
        assert DataValidator.validate_profile_type("Employee") == "Employee"
        assert DataValidator.validate_profile_type("Team") == "Team"

    def test_validate_profile_type_invalid(self):
        """Test validation fails for invalid profile type"""
        with pytest.raises(DataValidationError, match="Invalid profile type"):
            DataValidator.validate_profile_type("Invalid")
