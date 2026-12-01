import unittest
from read_input import read_input


class RecordsTest(unittest.TestCase):
    def test_scene_inputs(self):
        '两个频带一处重叠，独立瓶实际停在另一层。'
        _, r = read_input()
        self.assertGreater(r['events'][3]['target'],2)
        self.assertLess(r['events'][6]['closedDepth'][1],2)
        self.assertLess(r['events'][4]['tick'],r['events'][6]['tick'])
