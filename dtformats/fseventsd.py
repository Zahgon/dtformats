# -*- coding: utf-8 -*-
"""MacOS fseventsd files."""

import pygzipf

from dtformats import data_format


class FseventsFile(data_format.BinaryDataFile):
  """MacOS fseventsd file."""

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric and dtFormats definition files.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile('fseventsd.yaml')

  _DEBUG_INFORMATION = data_format.BinaryDataFile.ReadDebugInformationFile(
      'fseventsd.debug.yaml', custom_format_callbacks={
          'signature': '_FormatStreamAsString'})

  # The version 1 format was used in Mac OS X 10.5 (Leopard) through macOS 10.12
  # (Sierra).
  _DLS_V1_SIGNATURE = b'1SLD'

  # The version 2 format was introduced in MacOS High Sierra (10.13).
  _DLS_V2_SIGNATURE = b'2SLD'

  def __init__(self, debug=False, output_writer=None):
    """Initializes a MacOS fseventsd file.

    Args:
      debug (Optional[bool]): True if debug information should be written.
      output_writer (Optional[OutputWriter]): output writer.
    """
    super(FseventsFile, self).__init__(
        debug=debug, output_writer=output_writer)

  def _ReadDLSPageHeader(self, file_object, file_offset):
    """Reads a DLS page header.

    Args:
      file_object (pygzipf.file): file-like object of the uncompressed data
          within a gzip file.
      file_offset (int): offset of the start of the page header, relative
          to the start of the file.

    Returns:
      tuple[dls_page_header, int]: page header and number of bytes read.

    Raises:
      ParseError: if the page header cannot be read.
    """
    pass

  def _ReadDLSRecord(self, file_object, file_offset, format_version):
    """Reads a DLS record.

    Args:
      file_object (pygzipf.file): file-like object of the uncompressed data
          within a gzip file.
      file_offset (int): offset of the start of the page entry, relative
          to the start of the file.
      format_version (int): format version.

    Returns:
      tuple[dls_record_v1|dls_record_v2, int]: record and number of bytes read.

    Raises:
      ParseError: if the record cannot be read.
    """
    pass

  def ReadFileObject(self, file_object):
    """Reads a MacOS fseventsd file-like object.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the file cannot be read.
    """
    pass
