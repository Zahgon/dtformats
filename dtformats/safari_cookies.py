# -*- coding: utf-8 -*-
"""Safari Cookies (Cookies.binarycookies) files."""

import datetime

from dtfabric.runtime import data_maps as dtfabric_data_maps

from dtformats import data_format
from dtformats import errors


class BinaryCookiesFile(data_format.BinaryDataFile):
  """Safari Cookies (Cookies.binarycookies) file."""

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric definition file.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile('safari_cookies.yaml')

  def __init__(self, debug=False, output_writer=None):
    """Initializes a Safari Cookies (Cookies.binarycookies) file.

    Args:
      debug (Optional[bool]): True if debug information should be written.
      output_writer (Optional[OutputWriter]): output writer.
    """
    super(BinaryCookiesFile, self).__init__(
        debug=debug, output_writer=output_writer)
    self._page_sizes = []

  def _DebugPrintFileHeader(self, file_header):
    """Prints file header debug information.

    Args:
      file_header (binarycookies_file_header): file header.
    """
    pass

  def _DebugPrintRecordHeader(self, record_header):
    """Prints record header debug information.

    Args:
      record_header (binarycookies_record_header): record header.
    """
    pass

  def _ReadCString(self, page_data, string_offset):
    """Reads a string from the page data.

    Args:
      page_data (bytes): page data.
      string_offset (int): offset of the string relative to the start
          of the page.

    Returns:
      str: string.

    Raises:
      ParseError: if the string cannot be read.
    """
    pass

  def _ReadFileFooter(self, file_object):
    """Reads the file footer.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the file footer cannot be read.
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

  def _ReadPage(self, file_object, file_offset, page_size):
    """Reads a page.

    Args:
      file_object (file): file-like object.
      file_offset (int): offset of the data relative to the start of
          the file-like object.
      page_size (int): page size.

    Raises:
      ParseError: if the page cannot be read.
    """
    pass

  def _ReadPages(self, file_object):
    """Reads the pages.

    Args:
      file_object (file): file-like object.
    """
    pass

  def _ReadRecord(self, page_data, record_offset):
    """Reads a record from the page data.

    Args:
      page_data (bytes): page data.
      record_offset (int): offset of the record relative to the start
          of the page.

    Raises:
      ParseError: if the record cannot be read.
    """
    pass

  def ReadFileObject(self, file_object):
    """Reads a Safari Cookies (Cookies.binarycookies) file-like object.

    Args:
      file_object (file): file-like object.
    """
    pass
