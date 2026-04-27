# -*- coding: utf-8 -*-
"""Apple System Log (ASL) files."""

from dtformats import data_format
from dtformats import errors


class AppleSystemLogFile(data_format.BinaryDataFile):
  """Apple System Log (.asl) file."""

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric and dtFormats definition files.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile('asl.yaml')

  _DEBUG_INFORMATION = data_format.BinaryDataFile.ReadDebugInformationFile(
      'asl.debug.yaml', custom_format_callbacks={
          'posix_time': '_FormatIntegerAsPosixTime',
          'record_flags': '_FormatRecordFlags',
          'signature': '_FormatStreamAsString'})

  # Most significant bit of a 64-bit string offset.
  _STRING_OFFSET_MSB = 1 << 63

  def _FormatRecordFlags(self, integer):
    """Formats record flags.

    Args:
      integer (int): integer.

    Returns:
      str: integer formatted as record flags.
    """
    pass

  def _ReadFileHeader(self, file_object):
    """Reads the file header.

    Args:
      file_object (file): file-like object.

    Returns:
      asl_file_header: file header.

    Raises:
      ParseError: if the file header cannot be read.
    """
    pass

  def _ReadRecord(self, file_object, file_offset):
    """Reads a record.

    Args:
      file_object (file): file-like object.
      file_offset (int): offset of the record relative to the start of the file.

    Returns:
      int: next record offset.

    Raises:
      ParseError: if the record cannot be read.
    """
    pass

  def _ReadRecordExtraField(self, byte_stream, file_offset):
    """Reads a record extra field.

    Args:
      byte_stream (bytes): byte stream.
      file_offset (int): offset of the record extra field relative to
          the start of the file.

    Returns:
      asl_record_extra_field: record extra field.

    Raises:
      ParseError: if the record extra field cannot be read.
    """
    pass

  def _ReadRecordString(self, file_object, string_offset):
    """Reads a record string.

    Args:
      file_object (file): file-like object.
      string_offset (int): offset of the string relative to the start of
          the file.

    Returns:
      str: record string or None if string offset is 0.

    Raises:
      ParseError: if the record string cannot be read.
    """
    pass

  def ReadFileObject(self, file_object):
    """Reads an Apple System Log file-like object.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the file cannot be read.
    """
    pass
