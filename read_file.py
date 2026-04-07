#-*-coding: UTF-8-*-
#####Units: Length-m, Force-kN, mass-ton, Stress-kpa(10e-3MPa), g=9.81m/s2
#####Units: Length-mm, Force-N, mass-ton, Stress-Mpa, g=9810mm/s2 pho=ton/mm3
#########################################################################
#  Author: Mingke Li
#  Environemet: Successfully executed in python 3.8
#  Date: 2023-02-27
#########################################################################
########################---导入必要模块---#################################
import os
import shutil
import numpy as np
from abaqus import *
from abaqusConstants import *
from symbolicConstants import *
from caeModules import *
from odbAccess import *
import regionToolset
import os


class TxtTableReader():
    """
    从以空格/制表符分隔的TXT表格文件中读取数据，不使用字典，每行作为列表存储。
    """

    def __init__(self, filepath):
        """
        初始化读取器并立即读取数据。

        参数:
            filepath (str): .txt 文件路径
        """
        self.filepath = filepath
        self.data = self._read()

    def _auto_convert(self, val):
        """
        尝试将字符串转换为 int 或 float，失败则保留为字符串。
        """
        try:
            return int(val) if '.' not in val else float(val)
        except ValueError:
            return val

    def _read(self):
        """
        实际的读取过程。
        返回：
            List[List]：每行一个列表，构成二维列表
        """
        data = []
        with open(self.filepath, 'r') as f:
            for line in f:
                if not line.strip():
                    continue
                parts = line.strip().split()
                values = [self._auto_convert(p) for p in parts]
                data.append(values)
        return data

    def get_all(self):
        """
        返回全部数据。

        返回:
            List[List]：二维数据列表
        """
        return self.data

    def get_row(self, idx):
        """
        获取第 idx 行数据（从0开始）

        参数:
            idx (int): 行索引

        返回:
            List：该行的变量值列表
        """
        return self.data[idx]

    def get_column(self, col_idx):
        """
        获取某一列的所有值

        参数:
            col_idx (int): 列索引

        返回:
            List：该列的值
        """
        return [row[col_idx] for row in self.data if len(row) > col_idx]