# -*- coding: utf-8 -*-
"""Mac OS backgrounditems.btm bookmark data."""

from dtformats import data_format
from dtformats import errors


class MacOSBackgroundItemBookmarkData(data_format.BinaryDataFile):
  """Mac OS backgrounditems.btm bookmark data."""

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric and dtFormats definition files.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile('bookmark_data.yaml')

  _DEBUG_INFORMATION = data_format.BinaryDataFile.ReadDebugInformationFile(
      'bookmark_data.debug.yaml', custom_format_callbacks={
          'array_of_decimals': '_FormatArrayOfIntegersAsDecimals',
          'array_of_tagged_values': '_FormatArrayOfTaggedValues',
          'signature': '_FormatStreamAsString'})

  def __init__(self, debug=False, output_writer=None):
    """Initializes Mac OS backgrounditems.btm bookmark data.

    Args:
      debug (Optional[bool]): True if debug information should be written.
      output_writer (Optional[OutputWriter]): output writer.
    """
    super(MacOSBackgroundItemBookmarkData, self).__init__(
        debug=debug, output_writer=output_writer)

  def _FormatArrayOfTaggedValues(self, array):
    """Formats an array of tagged values.

    Args:
      array (list[bookmark_data_tagged_value]): array of tagged values.

    Returns:
      str: formatted array of tagged values.
    """
    pass

  def _ReadDataRecord(self, file_object, file_offset):
    """Reads a data record.

    Args:
      file_object (file): file-like object.
      file_offset (int): offset of the data record relative to the start of the
          file.

    Returns:
      bookmark_data_record: data record.

    Raises:
      ParseError: if the data record cannot be read.
    """
    pass

  def _ReadHeader(self, file_object, file_offset):
    """Reads a header.

    Args:
      file_object (file): file-like object.
      file_offset (int): offset of the header relative to the start of the file.

    Returns:
      bookmark_data_header: header.

    Raises:
      ParseError: if the header cannot be read.
    """
    pass

  def _ReadIntegersArray(
      self, file_object, data_area_offset, data_record_offsets):
    """Reads an integers array.

    Args:
      file_object (file): file-like object.
      data_area_offset (int): offset of the data area relative to the start of
          the file.
      data_record_offsets (list[int]): offsets of the entry data records.

    Returns:
      list[str]: integers.
    """
    pass

  def _ReadStringsArray(
      self, file_object, data_area_offset, data_record_offsets):
    """Reads a strings array.

    Args:
      file_object (file): file-like object.
      data_area_offset (int): offset of the data area relative to the start of
          the file.
      data_record_offsets (list[int]): offsets of the entry data records.

    Returns:
      list[str]: strings.
    """
    pass

  def _ReadTableOfContents(self, file_object, file_offset):
    """Reads a table of contents (TOC).

    Args:
      file_object (file): file-like object.
      file_offset (int): offset of the table of contents (TOC) relative to the
          start of the file.

    Returns:
      bookmark_data_toc: table of contents (TOC).

    Raises:
      ParseError: if the table of contents (TOC) cannot be read.
    """
    pass

  def ReadFileObject(self, file_object):
    """Reads a Mac OS backgrounditems.btm bookmark data file-like object.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the file cannot be read.
    """
    pass
