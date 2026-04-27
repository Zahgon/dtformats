# -*- coding: utf-8 -*-
"""Mac OS com.apple.loginitems.plist Alias data."""

from dfdatetime import hfs_time as dfdatetime_hfs_time

from dtformats import data_format
from dtformats import errors


class MacOSLoginItemAliasData(data_format.BinaryDataFile):
  """Mac OS com.apple.loginitems.plist Alias data."""

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric and dtFormats definition files.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile('alias_data.yaml')

  _DEBUG_INFORMATION = data_format.BinaryDataFile.ReadDebugInformationFile(
      'alias_data.debug.yaml', custom_format_callbacks={
          'array_of_decimals': '_FormatArrayOfIntegersAsDecimals',
          'hfs_time': '_FormatIntegerAsHFSTime',
          'hfs_time_64bit': '_FormatIntegerAsHFSTime64bit'})

  def __init__(self, debug=False, output_writer=None):
    """Initializes Mac OS com.apple.loginitems.plist Alias data.

    Args:
      debug (Optional[bool]): True if debug information should be written.
      output_writer (Optional[OutputWriter]): output writer.
    """
    super(MacOSLoginItemAliasData, self).__init__(
        debug=debug, output_writer=output_writer)

  def _FormatIntegerAsHFSTime64bit(self, integer):
    """Formats an integer as a HFS date and time value.

    Args:
      integer (int): integer.

    Returns:
      str: integer formatted as a HFS date and time value.
    """
    pass

  def _ReadRecordHeader(self, file_object, file_offset):
    """Reads a record header.

    Args:
      file_object (file): file-like object.
      file_offset (int): offset of the record header relative to the start of
          the file.

    Returns:
      alias_data_record_header: record header.

    Raises:
      ParseError: if the record header cannot be read.
    """
    pass

  def _ReadRecordV2(self, file_object, file_offset):
    """Reads a version 2 record.

    Args:
      file_object (file): file-like object.
      file_offset (int): offset of the record data relative to the start of the
          file.

    Returns:
      alias_data_record_v2: record.

    Raises:
      ParseError: if the record cannot be read.
    """
    pass

  def _ReadRecordV3(self, file_object, file_offset):
    """Reads a version 3 record.

    Args:
      file_object (file): file-like object.
      file_offset (int): offset of the record data relative to the start of the
          file.

    Returns:
      alias_data_record_v3: record.

    Raises:
      ParseError: if the record cannot be read.
    """
    pass

  def _ReadTaggedValue(self, file_object, file_offset):
    """Reads a tagged value.

    Args:
      file_object (file): file-like object.
      file_offset (int): offset of the tagged value relative to the start of the
          file.

    Returns:
      tuple[alias_data_tagged_value, int]: tagged value and the number of bytes
          read.

    Raises:
      ParseError: if the tagged value cannot be read.
    """
    pass

  def ReadFileObject(self, file_object):
    """Reads a Mac OS com.apple.loginitems.plist Alias data file-like object.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the file cannot be read.
    """
    pass
