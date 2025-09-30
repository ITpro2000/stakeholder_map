import numpy as np

from enum import IntEnum, Enum

def distance_for_text():
    """
    Устранение перекрытия
    """
    dx = np.random.uniform(-0.2, 0.2)
    dy = np.random.uniform(-0.2, 0.2)
    return dx, dy

class Quadrant(IntEnum):
    """
    Значения классификатора стейкхолдеров
    """
    # Высокое влияние высокий интерес
    Q1 = 1
    # Высокое влияние низкий интерес
    Q2 = 2
    # Низкое влияние высокий интерес
    Q3 = 3
    # Низкое влияние низкий интерес
    Q4 = 4
    

def classify_stakeholder(row: dict) -> Quadrant:
    """
    Классифицирует стейкхолдеров по квадрантам влияния
    """
    if row["influence"] >= 3 and row["interest"] >= 3:
        return Quadrant.Q1
    elif row["influence"] >= 3 and row["interest"] < 3:
        return Quadrant.Q2
    elif row["influence"] < 3 and row["interest"] >= 3:
        return Quadrant.Q3
    else:
        return Quadrant.Q4


class CommonClassifier(Enum):
    """
    Обобщенная степень влияния
    """
    LOW = 1 # Низкая
    MIDDLE = 10 # Средняя
    HIGH = 100 # Высокая
    ULTRA = 1000 # Очень высокая

    def __str__(self):
        return self.name
    
    def __repr__(self):
        return self.name

    def __int__(self):
        return self.value
    

class CentralityClissifier():
    """
    Осуществляет обобщенную классификацию величин, на основе расчитанных процентилей
    """
    
    def __init__(self, values):
        self.percentiles = np.percentile(values, [25, 50, 75])

    def classify(self, value) -> CommonClassifier:
        if value <= self.percentiles[0]:
            return CommonClassifier.LOW
        elif value <= self.percentiles[1]:
            return CommonClassifier.MIDDLE
        elif value <= self.percentiles[2]:
            return CommonClassifier.HIGH
        else:
            return CommonClassifier.ULTRA


def get_node_size(graph, df, value_col):
    """
    Вычисляет размер узлов для отображения
    """
    sizes = []
    for node in graph.nodes():
        val = df.at[node, value_col] * 10000
        if val < 300:
            val = 300
        sizes.append(val)
    return sizes


def get_node_color(graph, df, comm_col):
    """
    Формирует цветовую гамму злов в зависимости от обобщенной степени влияния
    """
    node_colors = []
    for node in graph.nodes():
        comm_class = df.at[node, comm_col]
        if comm_class == CommonClassifier.ULTRA:
            node_colors.append('red')
        elif comm_class == CommonClassifier.HIGH:
            node_colors.append('orange')
        else:
            node_colors.append('lightblue')
    return node_colors