# -*- coding: utf-8 -*-
"""LevelDB database files."""

import abc

import snappy
import zstd

from dtfabric import errors as dtfabric_errors
from dtfabric.runtime import data_maps as dtfabric_data_maps

from dtformats import data_format
from dtformats import errors


class LevelDBDatabaseBlockHandle(object):
  """LevelDB block handle.

  Attributes:
    offset (int): block offset.
    size (int): block size.
  """

  def __init__(self, offset, size):
    """Initializes a LevelDB block handle.

    Args:
      offset (int): block offset.
      size (int): block size.
    """
    super(LevelDBDatabaseBlockHandle, self).__init__()
    self.offset = offset
    self.size = size


class LevelDBDatabaseTableEntry(object):
  """LevelDB table entry.

  Attributes:
    key (bytes): key.
    sequence_number (int): sequence number.
    value (bytes): value.
    value_type (int): value type.
  """

  def __init__(self, key, sequence_number, value_type, value):
    """Initializes a LevelDB table entry.

    Args:
      key (bytes): key.
      sequence_number (int): sequence number.
      value_type (int): value type.
      value (bytes): value.
    """
    super(LevelDBDatabaseTableEntry, self).__init__()
    self.key = key
    self.sequence_number = sequence_number
    self.value_type = value_type
    self.value = value


class LevelDBDatabaseFile(data_format.BinaryDataFile):
  """LevelDB file."""

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric and dtFormats definition files.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile('leveldb.yaml')

  _DEBUG_INFORMATION = data_format.BinaryDataFile.ReadDebugInformationFile(
      'leveldb.debug.yaml')

  # TODO: add custom formatter to print log record type.
  # TODO: add custom formatter to print compression type.

  _LOG_RECORD_TYPES = {
      1: 'FULL',
      2: 'FIRST',
      3: 'MIDDLE',
      4: 'LAST'}

  _VALUE_TYPES = {
      0: 'kTypeDeletion',
      1: 'kTypeValue'}

  def _ReadVariableSizeInteger(self, data):
    """Reads a variable size integer.

    Args:
      data (bytes): data.

    Returns:
      tuple[int, int]: integer value and number of bytes read.
    """
    pass

  @abc.abstractmethod
  def ReadFileObject(self, file_object):
    """Reads binary data from a file-like object.

    Args:
      file_object (file): file-like object.
    """


class LevelDBDatabaseLogFile(LevelDBDatabaseFile):
  """LevelDB write ahead log (.log) file."""

  def _ReadBlock(self, file_object, file_offset):
    """Reads a block.

    Args:
      file_object (file): file-like object.
      file_offset (int): offset of the block relative to the start of the file.

    Returns:
      tuple[leveldb_log_block, int]: block and number of bytes read.

    Raises:
      ParseError: if the block cannot be read.
    """
    pass

  def _ReadRecord(self, file_offset, data, data_size):
    """Reads a record.

    Args:
      file_offset (int): offset of the record relative to the start of the file.
      data (bytes): record data.
      data_size (int): record data size.

    Raises:
      ParseError: if the record cannot be read.
    """
    pass

  def _ReadRecordValueHeader(self, file_offset, data):
    """Reads a value header.

    Args:
      file_offset (int): offset of the record relative to the start of the file.
      data (bytes): record data.

    Returns:
      tuple[leveldb_log_value_header, int]: value header and number of bytes
          read.

    Raises:
      ParseError: if the value header cannot be read.
    """
    pass

  def _ReadRecordValueSlice(self, data, description):
    """Reads a slice record value.

    Args:
      data (bytes): value data.
      description (str): description of the value.

    Returns:
      tuple[bytes, int]: slice value and number of bytes read.

    Raises:
      ParseError: if the value cannot be read.
    """
    pass

  def ReadFileObject(self, file_object):
    """Reads a LevelDB write ahead log file-like object.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the file cannot be read.
    """
    pass


class LevelDBDatabaseDescriptorFile(LevelDBDatabaseLogFile):
  """LevelDB descriptor file."""

  _VALUE_TAGS = {
      1: 'kComparator',
      2: 'kLogNumber',
      3: 'kNextFileNumber',
      4: 'kLastSequence',
      5: 'kCompactPointer',
      6: 'kDeletedFile',
      7: 'kNewFile',
      9: 'kPrevLogNumber'}

  def _ReadRecord(self, file_offset, data, data_size):
    """Reads a record.

    Args:
      file_offset (int): offset of the record relative to the start of the file.
      data (bytes): record data.
      data_size (int): record data size.

    Raises:
      ParseError: if the record cannot be read.
    """
    pass

  def _ReadRecordValueInteger(self, data, description):
    """Reads an integer record value.

    Args:
      data (bytes): value data.
      description (str): description of the value.

    Returns:
      tuple[int, int]: integer value and number of bytes read.

    Raises:
      ParseError: if the value cannot be read.
    """
    pass

  def _ReadRecordValueString(self, data, description):
    """Reads a string record value.

    Args:
      data (bytes): value data.
      description (str): description of the value.

    Returns:
      tuple[str, int]: string value and number of bytes read.

    Raises:
      ParseError: if the value cannot be read.
    """
    pass


class LevelDBDatabaseTableFile(LevelDBDatabaseFile):
  """LevelDB database sorted tables (.ldb) file."""

  def __init__(self, debug=False, file_system_helper=None, output_writer=None):
    """Initializes a LevelDB file.

    Args:
      debug (Optional[bool]): True if debug information should be written.
      file_system_helper (Optional[FileSystemHelper]): file system helper.
      output_writer (Optional[OutputWriter]): output writer.
    """
    super(LevelDBDatabaseTableFile, self).__init__(
        debug=debug, file_system_helper=file_system_helper,
        output_writer=output_writer)
    self._index_block_offset = None
    self._index_block_size = None

  def _ReadBlock(self, file_object, file_offset, block_data_size, description):
    """Reads a block.

    Args:
      file_object (file): file-like object.
      file_offset (int): offset of the block relative to the start of the file.
      block_data_size (int): size of the block data.
      description (str): description of the table.

    Returns:
      bytes: block data.

    Raises:
      ParseError: if the block cannot be read.
    """
    pass

  def _ReadBlockHandle(self, data, description):
    """Reads a  block handle.

    Args:
      data (bytes): value data.
      description (str): description of the block handle.

    Returns:
      tuple[LevelDBDatabaseBlockHandle, int]: block handle and number of bytes
          read.

    Raises:
      ParseError: if the block handle cannot be read.
    """
    pass

  def _ReadDataBlock(self, file_object, file_offset, block_data_size):
    """Reads a data block.

    Args:
      file_object (file): file-like object.
      file_offset (int): offset of the block containing the data relative to
         the start of the file.
      block_data_size (int): size of the block data.

    Yields:
      LevelDBDatabaseTableEntry: table entry.

    Raises:
      ParseError: if the index cannot be read.
    """
    pass

  def _ReadFileFooter(self, file_object):
    """Reads the file footer.

    Args:
      file_object (file): file-like object.

    Returns:
      leveldb_table_footer: file footer.

    Raises:
      ParseError: if the file footer cannot be read.
    """
    pass

  def _ReadIndexBlock(self, file_object, file_offset, block_data_size):
    """Reads the index block.

    Args:
      file_object (file): file-like object.
      file_offset (int): offset of the block containing the index block
         relative to the start of the file.
      block_data_size (int): size of the block data.

    Yields:
      LevelDBDatabaseTableEntry: table entry.

    Raises:
      ParseError: if the index cannot be read.
    """
    pass

  def _ReadMetaindexBlock(self, file_object, file_footer):
    """Reads a metaindex block.

    Args:
      file_object (file): file-like object.
      file_footer (leveldb_table_footer): file footer.

    Raises:
      ParseError: if the metaindex block cannot be read.
    """
    pass

  def _ReadTable(self, file_object, file_offset, block_data_size, description):
    """Reads a table.

    Args:
      file_object (file): file-like object.
      file_offset (int): offset of the block containing the tabel relative to
         the start of the file.
      block_data_size (int): size of the block data.
      description (str): description of the table.

    Yields:
      LevelDBDatabaseTableEntry: table entry.

    Raises:
      ParseError: if the table cannot be read.
    """
    pass

  def ReadFileObject(self, file_object):
    """Reads a LevelDB database stored tables file-like object.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the file cannot be read.
    """
    pass

  def ReadTableEntries(self):
    """Reads the table entries.

    Yields:
      LevelDBDatabaseTableEntry: table entry.

    Raises:
      ParseError: if the table entries cannot be read.
    """
    pass
