# -*- coding: utf-8 -*-
"""Windows Recycler INFO2 files."""

from dtformats import data_format
from dtformats import errors


class RecyclerInfo2File(data_format.BinaryDataFile):
  """Windows Recycler INFO2 file."""

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric and dtFormats definition files.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile('recycler.yaml')

  _DEBUG_INFORMATION = data_format.BinaryDataFile.ReadDebugInformationFile(
      'recycler.debug.yaml', custom_format_callbacks={
          'ansi_string': '_FormatANSIString',
          'filetime': '_FormatIntegerAsFiletime'})

  def __init__(self, debug=False, output_writer=None):
    """Initializes a Windows Recycler INFO2 file.

    Args:
      debug (Optional[bool]): True if debug information should be written.
      output_writer (Optional[OutputWriter]): output writer.
    """
    super(RecyclerInfo2File, self).__init__(
        debug=debug, output_writer=output_writer)
    self._codepage = 'cp1252'
    self._file_entry_data_size = 0

  def _FormatANSIString(self, string):
    """Formats an ANSI string.

    Args:
      string (str): string.

    Returns:
      str: formatted ANSI string.

    Raises:
      ParseError: if the string could not be decoded.
    """
    pass

  def _ReadFileEntry(self, file_object):
    """Reads the file entry.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the file entry cannot be read.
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

  def ReadFileObject(self, file_object):
    """Reads a Windows Recycler INFO2 file-like object.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the file cannot be read.
    """
    pass
