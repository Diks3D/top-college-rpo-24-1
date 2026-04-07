import pytest
from my_func.math import sum

class TestMySum():

    @pytest.mark.slow
    @pytest.mark.parametrize("test_param,result_value", [
        ([4, 1, 3, 2], 10),
        ([-4, 3, -3, -5], -9),
        ([10, 0], 10)
    ], ids=["positive", "negative", "with_zero"])
    def test_my_sum_list(self, test_param, result_value):
        assert result_value == sum(test_param)

    @pytest.mark.parametrize("test_param", [
        ([4, True, 3, False, 4]),
        ([True, False])
    ])
    def test_my_sum_bool_value_exception(self, test_param):
        with pytest.raises(ValueError):
            sum(test_param)

    def test_my_sum_list_fail(self):
        test_param = [5, 4, 1, 3, 2]
        assert 10 != sum(test_param)

    @pytest.mark.not_used
    def test_my_sum_tuple(self):
        test_param = (4, 1, 3, 2)
        assert 10 == sum(test_param)

    @pytest.mark.not_used
    def test_my_sum_dict(self):
        test_param = {4, 1, 3, 2}
        assert 10 == sum(test_param)