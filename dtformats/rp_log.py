# -*- coding: utf-8 -*-
"""Windows Restore Point rp.log files."""

from dtformats import data_format


class RestorePointLogFile(data_format.BinaryDataFile):
  """Windows Restore Point rp.log file."""

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric definition file.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile('rp_log.yaml')

  # TODO: implement an item based lookup.
  _EVENT_TYPES = {
      0x00000064: 'BEGIN_SYSTEM_CHANGE',
      0x00000065: 'END_SYSTEM_CHANGE',
      0x00000066: 'BEGIN_NESTED_SYSTEM_CHANGE',
      0x00000067: 'END_NESTED_SYSTEM_CHANGE',
  }

  # TODO: implement an item based lookup.
  _RESTORE_POINT_TYPES = {
      0x00000000: 'APPLICATION_INSTALL',
      0x00000001: 'APPLICATION_UNINSTALL',
      0x0000000a: 'DEVICE_DRIVER_INSTALL',
      0x0000000c: 'MODIFY_SETTINGS',
      0x0000000d: 'CANCELLED_OPERATION',
  }

  def __init__(self, debug=False, output_writer=None):
    """Initializes a Windows Restore Point rp.log file.

    Args:
      debug (Optional[bool]): True if debug information should be written.
      output_writer (Optional[OutputWriter]): output writer.
    """
    super(RestorePointLogFile, self).__init__(
        debug=debug, output_writer=output_writer)

  def _DebugPrintFileFooter(self, file_footer):
    """Prints file footer debug information.

    Args:
      file_footer (rp_log_file_footer): file footer.
    """
    pass

  def _DebugPrintFileHeader(self, file_header):
    """Prints file header debug information.

    Args:
      file_header (rp_log_file_header): file header.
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

  def ReadFileObject(self, file_object):
    """Reads a Windows Restore Point rp.log file-like object.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the file cannot be read.
    """
    pass
