#!/usr/bin/env python3
# *************************************************************************** #
#                                                                             #
#                                                         :::      ::::::::   #
#   data_processor.py                                   :+:      :+:    :+:   #
#                                                     +:+ +:+         +:+     #
#   By: berkceli@student.42istanbul.com.tr          +#+  +:+       +#+        #
#                                                 +#+#+#+#+#+   +#+           #
#   Created: 2026/05/30 01:17:50 by berkceli           #+#    #+#             #
#   Updated: 2026/06/25 10:37:23 by berkceli          ###   ########.fr       #
#                                                                             #
# *************************************************************************** #

from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):
    def __init__(self):
        self.data_log = []
        self._count = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        if not self.data_log:
            raise IndexError("No data to output")
        value = self.data_log.pop(0)
        rank = self._count
        self._count += 1
        return (rank, value)


class NumericalProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, (int, float)):
            return True
        elif isinstance(data, list):
            if all(isinstance(item, (int, float)) for item in data):
                return True
        return False

    def ingest(self, data: Any) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")
        new_data = data if isinstance(data, list) else [data]
        for value in new_data:
            self.data_log.append(str(value))


class TextProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, str):
            return True
        elif isinstance(data, list):
            if all(isinstance(item, str) for item in data):
                return True
        return False

    def ingest(self, data: Any) -> None:
        if not self.validate(data):
            raise ValueError("Not text")
        new_data = data if isinstance(data, list) else [data]

        for val in new_data:
            self.data_log.append(val)


class LogProcessor(DataProcessor):
    def validate(self, data: Any):
        if isinstance(data, dict):
            if all(isinstance(key, str) and isinstance(val, str) for key, val in data.items()):
                return True
        elif isinstance(data, list):
            if all((isinstance(item, dict) and isinstance(key, str) and
                    isinstance(val, str) for key, val in item.items())
                    for item in data):
                return True
        return False

    def ingest(self, data: Any) -> None:
        if not self.validate(data):
            raise ValueError("No data")

        new_data = data if isinstance(data, list) else [data]

        for items in new_data:
            level = items.get('log_level', 'UNKNOWN')
            msg = items.get('log_message', '')
            self.data_log.append(f"{level}: {msg}")
