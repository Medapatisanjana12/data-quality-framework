from .expectations.not_null import NotNullExpectation
from .expectations.unique import UniqueExpectation
from .expectations.datatype import TypeExpectation
from .expectations.in_set import InSetExpectation
from .expectations.between import BetweenExpectation
from .expectations.mean_between import MeanBetweenExpectation
from .expectations.row_count import RowCountExpectation


EXPECTATION_REGISTRY = {
    "expect_column_to_not_be_null": NotNullExpectation,
    "expect_column_values_to_be_unique": UniqueExpectation,
    "expect_column_values_to_be_of_type": TypeExpectation,
    "expect_column_values_to_be_in_set": InSetExpectation,
    "expect_column_values_to_be_between": BetweenExpectation,
    "expect_column_mean_to_be_between": MeanBetweenExpectation,
    "expect_table_row_count_to_be_between": RowCountExpectation,
}
