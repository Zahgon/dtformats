# -*- coding: utf-8 -*-
"""dfVFS helpers."""

from dfvfs.helpers import command_line as dfvfs_command_line
from dfvfs.helpers import volume_scanner as dfvfs_volume_scanner
from dfvfs.lib import definitions as dfvfs_definitions
from dfvfs.path import factory as path_spec_factory
from dfvfs.resolver import resolver as dfvfs_resolver

from dtformats import file_system


class DFVFSFileSystemHelper(
    file_system.FileSystemHelper, dfvfs_volume_scanner.VolumeScanner):
  """dfVFS file system helper."""

  def __init__(self, mediator):
    """dfVFS file system helper.

    Args:
      mediator (dfvfs.VolumeScannerMediator): mediator.
    """
    super(DFVFSFileSystemHelper, self).__init__()
    self._file_system = None
    self._parent_path_spec = None
    self._mediator = mediator

  def BasenamePath(self, path):
    """Determines the basename of the path.

    Args:
      path (str): path.

    Returns:
      str: basename of the path.
    """
    pass

  def CheckFileExistsByPath(self, path):
    """Checks if a specific file exists.

    Args:
      path (str): path of the file.

    Returns:
      bool: True if the file exists, False otherwise.
    """
    pass

  def DirnamePath(self, path):
    """Determines the directory name of the path.

    Args:
      path (str): path.

    Returns:
      str: directory name of the path or None.
    """
    pass

  def GetFileSizeByPath(self, path):
    """Retrieves the size of a specific file.

    Args:
      path (str): path of the file.

    Returns:
      int: size of the file in bytes or None if not available.
    """
    pass

  def JoinPath(self, path_segments):
    """Joins the path segments into a path.

    Args:
      path_segments (list[str]): path segments.

    Returns:
      str: joined path segments prefixed with the path separator.
    """
    pass

  def ListDirectory(self, path):
    """Lists the entries in a directory.

    Args:
      path (str): path of the directory.

    Yields:
      str: name of a directory entry.
    """
    pass

  def OpenFileByPath(self, path):
    """Opens a specific file.

    Args:
      path (str): path of the file.

    Returns:
      file: file-like object of the file.
    """
    pass

  def OpenFileSystem(self, path_spec):
    """Opens a file system.

    Args:
      path_spec (dfvfs.PathSpec): file system path specification.
    """
    pass

  def SplitPath(self, path):
    """Splits the path into path segments.

    Args:
      path (str): path.

    Returns:
      list[str]: path segments without the root path segment, which is
          an empty string.
    """
    pass


def SetDFVFSBackEnd(back_end):
  """Sets the dfVFS back-end.

  Args:
    back_end (str): dfVFS back-end.
  """
  pass


def AddDFVFSCLIArguments(argument_parser):
  """Adds dfVFS command line arguments.

  Args:
    argument_parser (argparse.ArgumentParser): argument parser.
  """
  pass


def ParseDFVFSCLIArguments(options):
  """Parses dfVFS command line arguments.

  Args:
    options (argparse.Namespace): command line arguments.

  Returns:
    DFVFSFileSystemHelper: dfVFS file system helper or None if no file system
        could be found.
  """
  pass
