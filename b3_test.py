import unittest
from b3 import determine_winner


class TestTournamentLogic(unittest.TestCase):

    def test_team_a_wins(self):
        """Test Case 1: Đội A giành chiến thắng (score_a > score_b)"""
        match_data = {
            "match_id": "M01",
            "team_a": "T1",
            "team_b": "GenG",
            "score_a": 2,
            "score_b": 0,
            "status": "Completed"
        }
        result = determine_winner(match_data)
        self.assertEqual(result, "T1", "Thất bại: Đội A thắng nhưng không trả về đúng tên Đội A.")

    def test_match_draw(self):
        """Test Case 2: Trận đấu kết thúc với kết quả Hòa (score_a == score_b)"""
        match_data = {
            "match_id": "M02",
            "team_a": "JDG",
            "team_b": "BLG",
            "score_a": 1,
            "score_b": 1,
            "status": "Completed"
        }
        result = determine_winner(match_data)
        self.assertEqual(result, "Draw", "Thất bại: Trận đấu hòa nhưng không trả về chữ 'Draw'.")

    def test_match_pending(self):
        """Test Case 3: Trận đấu chưa diễn ra (status = Pending)"""
        match_data = {
            "match_id": "M03",
            "team_a": "G2",
            "team_b": "FNC",
            "score_a": 0,
            "score_b": 0,
            "status": "Pending"
        }
        result = determine_winner(match_data)
        self.assertEqual(result, "Not Started", "Thất bại: Trận đấu chưa đá nhưng không trả về 'Not Started'.")


if __name__ == "__main__":
    unittest.main()