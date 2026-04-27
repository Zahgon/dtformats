# -*- coding: utf-8 -*-
"""Firefox cache version 1 files."""

import os

from dtformats import data_format
from dtformats import errors


class CacheMapFile(data_format.BinaryDataFile):
  """Firefox cache version 1 map file."""

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric and dtFormats definition files.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile('firefox_cache1.yaml')

  _DEBUG_INFORMATION = data_format.BinaryDataFile.ReadDebugInformationFile(
      'firefox_cache1.debug.yaml', custom_format_callbacks={
          'array_of_decimals': '_FormatArrayOfIntegersAsDecimals',
          'cache_location': '_FormatCacheLocation'})

  def __init__(self, debug=False, output_writer=None):
    """Initializes a Firefox cache map file.

    Args:
      debug (Optional[bool]): True if debug information should be written.
      output_writer (Optional[OutputWriter]): output writer.
    """
    super(CacheMapFile, self).__init__(
        debug=debug, output_writer=output_writer)

  def _FormatCacheLocation(self, integer):
    """Formats a cache location.

    Args:
      integer (int): integer.

    Returns:
      str: integer formatted as a cache location.
    """
    pass

  def _ReadFileHeader(self, file_object):
    """Reads a file header.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the file header cannot be read.
    """
    pass

  def _ReadRecord(self, file_object, file_offset):
    """Reads a record.

    Args:
      file_object (file): file-like object.
      file_offset (int): offset of the data relative to the start of
          the file-like object.

    Raises:
      ParseError: if the record cannot be read.
    """
    pass

  def ReadFileObject(self, file_object):
    """Reads a Firefox cache map file-like object.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the file cannot be read.
    """
    pass


class CacheBlockFile(data_format.BinaryDataFile):
  """Firefox cache version 1 block file."""

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric and dtFormats definition files.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile('firefox_cache1.yaml')

  _DEBUG_INFORMATION = data_format.BinaryDataFile.ReadDebugInformationFile(
      'firefox_cache1.debug.yaml', custom_format_callbacks={
          'cache_location': '_FormatCacheLocation',
          'posix_time': '_FormatIntegerAsPosixTime'})

  def __init__(self, debug=False, output_writer=None):
    """Initializes a Firefox cache map file.

    Args:
      debug (Optional[bool]): True if debug information should be written.
      output_writer (Optional[OutputWriter]): output writer.
    """
    super(CacheBlockFile, self).__init__(
        debug=debug, output_writer=output_writer)
    self._block_size = None

  def _FormatCacheLocation(self, integer):
    """Formats a cache location.

    Args:
      integer (int): integer.

    Returns:
      str: integer formatted as a cache location.
    """
    pass

  def _ReadCacheEntry(self, file_object, file_offset):
    """Reads a cache entry.

    Args:
      file_object (file): file-like object.
      file_offset (int): offset of the data relative to the start of
          the file-like object.

    Raises:
      ParseError: if the cache entry cannot be read.
    """
    pass

  def ReadFileObject(self, file_object):
    """Reads a Firefox cache block file-like object.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the file cannot be read.
    """
    pass
