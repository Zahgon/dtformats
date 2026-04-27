# -*- coding: utf-8 -*-
"""IndexedDB database files."""

from dtformats import leveldb


class IndexedDBDatabaseEntry(object):
  """IndexedDB entry.

  Attributes:
    key_segments (list[int|str]): key segments.
    sequence_number (int): sequence number.
    value (bytes): value.
    value_type (int): value type.
  """

  def __init__(self, key_segments, sequence_number, value_type, value):
    """Initializes a IndexedDB table entry.

    Args:
      key_segments (list[int|str]): key segments.
      sequence_number (int): sequence number.
      value_type (int): value type.
      value (bytes): value.
    """
    super(IndexedDBDatabaseEntry, self).__init__()
    self.key_segments = key_segments
    self.sequence_number = sequence_number
    self.value_type = value_type
    self.value = value


class IndexedDBDatabaseTableFile(leveldb.LevelDBDatabaseTableFile):
  """IndexedDB database sorted tables (.ldb) file."""

  def _ReadKeyPrefix(self, data):
    """Reads a key prefix.

    Args:
      data (bytes): data.

    Returns:
      tuple[tuple[int, int, int], int]: key prefix and number of bytes read.
    """
    pass

  def ReadEntries(self):
    """Reads the table entries.

    Yields:
      IndexedDBDatabaseEntry: entry.

    Raises:
      ParseError: if the entries cannot be read.
    """
    pass
