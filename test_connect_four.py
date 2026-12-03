import unittest

from connect_four import AI, EMPTY, HUMAN, ROWS, WINDOWS, best_move, drop, new_board, valid_moves, winner


class ConnectFourTest(unittest.TestCase):
    def test_there_are_69_ways_to_win(self):
        self.assertEqual(len(WINDOWS), 69)

    def test_pieces_stack_from_the_bottom(self):
        board = new_board()
        self.assertEqual(drop(board, 3, HUMAN), ROWS - 1)
        self.assertEqual(drop(board, 3, AI), ROWS - 2)

    def test_full_column_is_rejected(self):
        board = new_board()
        for _ in range(ROWS):
            drop(board, 0, HUMAN)
        self.assertNotIn(0, valid_moves(board))
        with self.assertRaises(ValueError):
            drop(board, 0, AI)

    def test_detects_horizontal_vertical_and_diagonal_wins(self):
        board = new_board()
        for c in range(4):
            drop(board, c, HUMAN)
        self.assertEqual(winner(board), HUMAN)

        board = new_board()
        for _ in range(4):
            drop(board, 6, AI)
        self.assertEqual(winner(board), AI)

        board = new_board()
        for i in range(4):
            board[ROWS - 1 - i][i] = AI
        self.assertEqual(winner(board), AI)

        self.assertIsNone(winner(new_board()))

    def test_ai_takes_a_winning_move(self):
        board = new_board()
        for c in (0, 1, 2):
            drop(board, c, AI)
        drop(board, 5, HUMAN)
        drop(board, 6, HUMAN)
        self.assertEqual(best_move(board, depth=3), 3)

    def test_ai_blocks_a_losing_move(self):
        board = new_board()
        for c in (0, 1, 2):
            drop(board, c, HUMAN)
        drop(board, 0, AI)
        drop(board, 1, AI)
        self.assertEqual(best_move(board, depth=4), 3)

    def test_search_leaves_board_unchanged(self):
        board = new_board()
        drop(board, 3, HUMAN)
        before = [row[:] for row in board]
        best_move(board, depth=4)
        self.assertEqual(board, before)
        self.assertEqual(sum(row.count(EMPTY) for row in board), 41)


if __name__ == "__main__":
    unittest.main()
