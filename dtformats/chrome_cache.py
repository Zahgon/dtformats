# -*- coding: utf-8 -*-
"""Chrome Cache files."""

import datetime
import logging

from dtfabric import errors as dtfabric_errors

from dtformats import data_format
from dtformats import errors
from dtformats import file_system


def SuperFastHash(key):
  """Function to calculate the super fast hash.

  Args:
    key (bytes): key for which to calculate the hash.

  Returns:
    int: hash of the key.
  """
  pass


class CacheAddress(object):
  """Cache address.

  Attributes:
    block_number (int): block data file number.
    block_offset (int): offset within the block data file.
    block_size (int): block size.
    filename (str): name of the block data file.
    value (int): cache address.
  """
  FILE_TYPE_SEPARATE = 0
  FILE_TYPE_BLOCK_RANKINGS = 1
  FILE_TYPE_BLOCK_256 = 2
  FILE_TYPE_BLOCK_1024 = 3
  FILE_TYPE_BLOCK_4096 = 4

  _BLOCK_DATA_FILE_TYPES = (
      FILE_TYPE_BLOCK_RANKINGS,
      FILE_TYPE_BLOCK_256,
      FILE_TYPE_BLOCK_1024,
      FILE_TYPE_BLOCK_4096)

  _FILE_TYPE_DESCRIPTIONS = {
      FILE_TYPE_SEPARATE: 'Separate file',
      FILE_TYPE_BLOCK_RANKINGS: 'Rankings block file',
      FILE_TYPE_BLOCK_256: '256 byte block file',
      FILE_TYPE_BLOCK_1024: '1024 byte block file',
      FILE_TYPE_BLOCK_4096: '4096 byte block file'}

  _FILE_TYPE_BLOCK_SIZES = (0, 36, 256, 1024, 4096)

  def __init__(self, cache_address):
    """Initializes a cache address.

    Args:
      cache_address (int): cache address.
    """
    super(CacheAddress, self).__init__()
    self.block_number = None
    self.block_offset = None
    self.block_size = None
    self.filename = None
    self.is_initialized = False
    self.value = cache_address

    if cache_address & 0x80000000:
      self.is_initialized = True

    self.file_type = (cache_address & 0x70000000) >> 28
    if not cache_address == 0x00000000:
      if self.file_type == self.FILE_TYPE_SEPARATE:
        file_selector = cache_address & 0x0fffffff
        self.filename = f'f_{file_selector:06x}'

      elif self.file_type in self._BLOCK_DATA_FILE_TYPES:
        file_selector = (cache_address & 0x00ff0000) >> 16
        self.filename = f'data_{file_selector:d}'

        file_block_size = self._FILE_TYPE_BLOCK_SIZES[self.file_type]
        self.block_number = cache_address & 0x0000ffff
        self.block_size = (cache_address & 0x03000000) >> 24
        self.block_size *= file_block_size
        self.block_offset = 8192 + (self.block_number * file_block_size)

  def GetDebugString(self):
    """Retrieves a debug string of the cache address object.

    Return:
      str: debug string of the cache address object.
    """
    pass


class CacheEntry(object):
  """Cache entry.

  Attributes:
    creation_time (int): creation time, in number of microseconds since
        since January 1, 1601, 00:00:00 UTC.
    hash (int): super fast hash of the key.
    key (byte): data of the key.
    next (int): cache address of the next cache entry.
    rankings_node (int): cache address of the rankings node.
  """

  def __init__(self):
    """Initializes a cache entry."""
    super(CacheEntry, self).__init__()
    self.creation_time = None
    self.hash = None
    self.key = None
    self.next = None
    self.rankings_node = None


class DataBlockFile(data_format.BinaryDataFile):
  """Chrome Cache data block file.

  Attributes:
    block_size (int): size of a data block.
    format_version (str): format version.
    number_of_entries (int): number of entries.
  """

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric and dtFormats definition files.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile('chrome_cache.yaml')

  _DEBUG_INFORMATION = data_format.BinaryDataFile.ReadDebugInformationFile(
      'chrome_cache.debug.yaml', custom_format_callbacks={
          'array_of_decimals': '_FormatArrayOfIntegersAsDecimals',
          'cache_address': '_FormatIntegerAsCacheAddress',
          'timestamp': '_FormatIntegerAsTimestamp'})

  # TODO: update empty, hints, updating and user.

  SIGNATURE = 0xc104cac3

  def __init__(self, debug=False, output_writer=None):
    """Initializes a Chrome Cache data block file.

    Args:
      debug (Optional[bool]): True if debug information should be written.
      output_writer (Optional[OutputWriter]): output writer.
    """
    super(DataBlockFile, self).__init__(
        debug=debug, output_writer=output_writer)
    self.block_size = None
    self.format_version = None
    self.number_of_entries = None

  def _DebugPrintAllocationBitmap(self, allocation_bitmap):
    """Prints allocation bitmap debug information.

    Args:
      allocation_bitmap (list[int]): allocation bitmap.
    """
    pass

  def _DebugPrintCacheEntryDataStreamSizes(self, array_of_integers):
    """Prints cache entry data stream sizes debug information.

    Args:
      array_of_integers (list[int]): array of integers.
    """
    pass

  def _DebugPrintCacheEntryDataStreamAddresses(self, array_of_integers):
    """Prints cache entry data stream addresses debug information.

    Args:
      array_of_integers (list[int]): array of integers.
    """
    pass

  def _DebugPrintCacheEntry(self, cache_entry):
    """Prints cache entry debug information.

    Args:
      cache_entry (chrome_cache_entry): cache entry.
    """
    pass

  def _DebugPrintFileHeader(self, file_header):
    """Prints file header debug information.

    Args:
      file_header (chrome_cache_data_block_file_header): file header.
    """
    pass

  def _FormatIntegerAsCacheAddress(self, integer):
    """Formats an integer as a cache address.

    Args:
      integer (int): integer.

    Returns:
      str: integer formatted as a cache address.
    """
    pass

  def _FormatIntegerAsTimestamp(self, integer):
    """Formats an integer as a Chrome timestamp.

    Args:
      integer (int): integer.

    Returns:
      str: integer formatted as a Chrome timestamp.
    """
    pass

  def _ReadFileHeader(self, file_object):
    """Reads the file header.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the file header cannot be read.
    """
    pass

  def ReadCacheEntry(self, block_offset):
    """Reads a cache entry.

    Args:
      block_offset (int): offset of the block that contains the cache entry.

    Returns:
      CacheEntry: a cache entry.

    Raises:
      ParseError: if the cache entry cannot be read.
    """
    pass

  def ReadFileObject(self, file_object):
    """Reads a Chrome Cache data block file-like object.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the file cannot be read.
    """
    pass


class IndexFile(data_format.BinaryDataFile):
  """Chrome Cache index file.

  Attributes:
    creation_time (int): date and time the file was created.
    format_version (str): format version.
    index_table (dict[str, object]): index table.
  """

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric and dtFormats definition files.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile('chrome_cache.yaml')

  _DEBUG_INFORMATION = data_format.BinaryDataFile.ReadDebugInformationFile(
      'chrome_cache.debug.yaml', custom_format_callbacks={
          'filename': '_FormatIntegerAsDataStreamFilename',
          'timestamp': '_FormatIntegerAsTimestamp'})

  SIGNATURE = 0xc103cac3

  def __init__(self, debug=False, output_writer=None):
    """Initializes a Chrome Cache index file.

    Args:
      debug (Optional[bool]): True if debug information should be written.
      output_writer (Optional[OutputWriter]): output writer.
    """
    super(IndexFile, self).__init__(debug=debug, output_writer=output_writer)
    self.creation_time = None
    self.format_version = None
    self.index_table = {}

  def _DebugPrintLRUData(self, lru_data):
    """Prints LRU data debug information.

    Args:
      lru_data (chrome_cache_index_file_lru_data): LRU data.
    """
    pass

  def _FormatIntegerAsDataStreamFilename(self, integer):
    """Formats an integer as a data stream filename.

    Args:
      integer (int): integer.

    Returns:
      str: integer formatted as a data stream filename.
    """
    pass

  def _FormatIntegerAsTimestamp(self, integer):
    """Formats an integer as a Chrome timestamp.

    Args:
      integer (int): integer.

    Returns:
      str: integer formatted as a Chrome timestamp.
    """
    pass

  def _ReadFileHeader(self, file_object):
    """Reads the file header.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the file header cannot be read.
    """
    pass

  def _ReadLRUData(self, file_object):
    """Reads the LRU data.

    Args:
      file_object (file): file-like object.
    """
    pass

  def _ReadIndexTable(self, file_object):
    """Reads the index table.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the index table cannot be read.
    """
    pass

  def ReadFileObject(self, file_object):
    """Reads a Chrome Cache index file-like object.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the file cannot be read.
    """
    pass


class ChromeCacheParser(object):
  """Chrome Cache parser."""

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric definition file.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile('chrome_cache.yaml')

  _UINT32LE = _FABRIC.CreateDataTypeMap('uint32le')

  def __init__(self, debug=False, file_system_helper=None, output_writer=None):
    """Initializes a Chrome Cache parser.

    Args:
      debug (Optional[bool]): True if debug information should be written.
      file_system_helper (Optional[FileSystemHelper]): file system helper.
      output_writer (Optional[OutputWriter]): output writer.
    """
    if not file_system_helper:
      file_system_helper = file_system.NativeFileSystemHelper()

    super(ChromeCacheParser, self).__init__()
    self._debug = debug
    self._file_system_helper = file_system_helper
    self._output_writer = output_writer

  def ParseDirectory(self, path):
    """Parses a Chrome Cache directory.

    Args:
      path (str): path of the directory.

    Raises:
      ParseError: if the directory cannot be read.
    """
    pass

  def ParseFile(self, path):
    """Parses a Chrome Cache file.

    Args:
      path (str): path of the file.

    Raises:
      ParseError: if the file cannot be read.
    """
    pass
