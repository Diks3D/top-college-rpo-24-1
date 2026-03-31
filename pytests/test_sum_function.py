import pytest

class TestSum():

    @pytest.mark.slow
    @pytest.mark.parametrize("test_param,result", [
        ([4, 1, 3, 2], 10),
        ([4, True, 3, False, 4], 12),
        ([-4, 3, -3, -5], -9),
        ([10, 0], 10)
    ],
    ids=["positive", "boolean", "negative", "with_zero"])
    def test_sum_list(self, test_param, result):
        assert result == sum(test_param)

    def test_sum_list_fail(self):
        test_param = [5, 4, 1, 3, 2]
        assert 10 != sum(test_param)

    @pytest.mark.not_used
    def test_sum_tuple(self):
        test_param = (4, 1, 3, 2)
        assert 10 == sum(test_param)

    @pytest.mark.not_used
    def test_sum_dict(self):
        test_param = {4, 1, 3, 2}
        assert 10 == sum(test_param)