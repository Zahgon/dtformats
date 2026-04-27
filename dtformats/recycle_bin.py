# -*- coding: utf-8 -*-
"""Windows Recycle.Bin metadata ($I) files."""

from dtformats import data_format
from dtformats import errors


class RecycleBinMetadataFile(data_format.BinaryDataFile):
  """Windows Recycle.Bin metadata ($I) file.

  Attributes:
    deletion_time (int): FILETIME timestamp of the date and time the original
        file was deleted.
    format_version (int): format version of the metadata file.
    original_filename (str): original name of the deleted file.
    original_size (int): original size of the deleted file.
  """

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric and dtFormats definition files.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile('recycle_bin.yaml')

  _DEBUG_INFORMATION = data_format.BinaryDataFile.ReadDebugInformationFile(
      'recycle_bin.debug.yaml', custom_format_callbacks={
          'filetime': '_FormatIntegerAsFiletime'})

  _SUPPORTED_FORMAT_VERSION = (1, 2)

  def __init__(self, debug=False, output_writer=None):
    """Initializes a Windows Recycle.Bin metadata ($I) file.

    Args:
      debug (Optional[bool]): True if debug information should be written.
      output_writer (Optional[OutputWriter]): output writer.
    """
    super(RecycleBinMetadataFile, self).__init__(
        debug=debug, output_writer=output_writer)
    self.deletion_time = None
    self.format_version = None
    self.original_filename = None
    self.original_file_size = None

  def _ReadFileHeader(self, file_object):
    """Reads the file header.

    Args:
      file_object (file): file-like object.

    Returns:
      recycle_bin_metadata_file_header: file header.

    Raises:
      ParseError: if the file header cannot be read.
    """
    pass

  def _ReadOriginalFilename(self, file_object, format_version):
    """Reads the original filename.

    Args:
      file_object (file): file-like object.
      format_version (int): format version.

    Returns:
      str: filename or None on error.

    Raises:
      ParseError: if the original filename cannot be read.
    """
    pass

  def ReadFileObject(self, file_object):
    """Reads a Windows Recycle.Bin metadata ($I) file-like object.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the file cannot be read.
    """
    pass
