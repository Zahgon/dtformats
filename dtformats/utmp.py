# -*- coding: utf-8 -*-
"""Utmp files."""

from dtformats import data_format
from dtformats import errors


class LinuxLibc6UtmpFile(data_format.BinaryDataFile):
  """A Linux libc6 utmp file."""

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric definition file.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile('utmp.yaml')

  _EMPTY_IP_ADDRESS = (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0)

  _TYPES_OF_LOGIN = {
      0: 'EMPTY',
      1: 'RUN_LVL',
      2: 'BOOT_TIME',
      3: 'NEW_TIME',
      4: 'OLD_TIME',
      5: 'INIT_PROCESS',
      6: 'LOGIN_PROCESS',
      7: 'USER_PROCESS',
      8: 'DEAD_PROCESS',
      9: 'ACCOUNTING'}

  def _DebugPrintEntry(self, entry):
    """Prints entry debug information.

    Args:
      entry (linux_libc6_utmp_entry): entry.
    """
    pass

  def _DecodeString(self, byte_stream, encoding='utf8'):
    """Decodes a string.

    Args:
      byte_stream (bytes): byte stream that contains the encoded string.
      encoding (Optional[str]): name of the encoding.

    Returns:
      str: decoded string.
    """
    pass

  def _ReadEntries(self, file_object):
    """Reads entries.

    Args:
      file_object (file): file-like object.
    """
    pass

  def ReadFileObject(self, file_object):
    """Reads an utmp file-like object.

    Args:
      file_object (file): file-like object.
    """
    pass

    # TODO: print trailing data


class MacOSXUtmpxFile(data_format.BinaryDataFile):
  """A Mac OS X 10.5 utmpx file."""

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric definition file.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile('utmp.yaml')

  _TYPES_OF_LOGIN = {
      0: 'EMPTY',
      1: 'RUN_LVL',
      2: 'BOOT_TIME',
      3: 'OLD_TIME',
      4: 'NEW_TIME',
      5: 'INIT_PROCESS',
      6: 'LOGIN_PROCESS',
      7: 'USER_PROCESS',
      8: 'DEAD_PROCESS',
      9: 'ACCOUNTING',
      10: 'SIGNATURE',
      11: 'SHUTDOWN_TIME'}

  def _DebugPrintEntry(self, entry):
    """Prints entry debug information.

    Args:
      entry (macosx_utmpx_entry): entry.
    """
    pass

  def _DecodeString(self, byte_stream, encoding='utf8'):
    """Decodes a string.

    Args:
      byte_stream (bytes): byte stream that contains the encoded string.
      encoding (Optional[str]): name of the encoding.

    Returns:
      str: decoded string.
    """
    pass

  def _ReadEntries(self, file_object):
    """Reads entries.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the entries cannot be read.
    """
    pass

  def ReadFileObject(self, file_object):
    """Reads an utmp file-like object.

    Args:
      file_object (file): file-like object.
    """
    pass

    # TODO: print trailing data
