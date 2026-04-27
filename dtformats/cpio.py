# -*- coding: utf-8 -*-
"""Copy in and out (CPIO) archive format files."""

import os

from dtformats import data_format
from dtformats import data_range
from dtformats import errors


class CPIOArchiveFileEntry(data_range.DataRange):
  """CPIO archive file entry.

  Attributes:
    data_offset (int): offset of the data.
    data_size (int): size of the data.
    group_identifier (int): group identifier (GID).
    inode_number (int): inode number.
    mode (int): file access mode.
    modification_time (int): modification time, in number of seconds since
        January 1, 1970 00:00:00.
    path (str): path.
    size (int): size of the file entry data.
    user_identifier (int): user identifier (UID).
  """

  def __init__(self, file_object, data_offset=0, data_size=0):
    """Initializes a CPIO archive file entry.

    Args:
      file_object (file): file-like object of the CPIO archive file.
      data_offset (Optional[int]): offset of the data.
      data_size (Optional[int]): size of the data.
    """
    super(CPIOArchiveFileEntry, self).__init__(
        file_object, data_offset=data_offset, data_size=data_size)
    self.group_identifier = None
    self.inode_number = None
    self.mode = None
    self.modification_time = None
    self.path = None
    self.size = None
    self.user_identifier = None


class CPIOArchiveFile(data_format.BinaryDataFile):
  """CPIO archive file.

  Attributes:
    file_format (str): CPIO file format.
    size (int): size of the CPIO file data.
  """

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric definition file.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile('cpio.yaml')

  # TODO: move path into structure.

  _CPIO_SIGNATURE_BINARY_BIG_ENDIAN = b'\x71\xc7'
  _CPIO_SIGNATURE_BINARY_LITTLE_ENDIAN = b'\xc7\x71'
  _CPIO_SIGNATURE_PORTABLE_ASCII = b'070707'
  _CPIO_SIGNATURE_NEW_ASCII = b'070701'
  _CPIO_SIGNATURE_NEW_ASCII_WITH_CHECKSUM = b'070702'

  _CPIO_ATTRIBUTE_NAMES_ODC = (
      'device_number', 'inode_number', 'mode', 'user_identifier',
      'group_identifier', 'number_of_links', 'special_device_number',
      'modification_time', 'path_size', 'file_size')

  _CPIO_ATTRIBUTE_NAMES_CRC = (
      'inode_number', 'mode', 'user_identifier', 'group_identifier',
      'number_of_links', 'modification_time', 'path_size',
      'file_size', 'device_major_number', 'device_minor_number',
      'special_device_major_number', 'special_device_minor_number',
      'checksum')

  def __init__(self, debug=False, output_writer=None):
    """Initializes a CPIO archive file.

    Args:
      debug (Optional[bool]): True if debug information should be written.
      output_writer (Optional[OutputWriter]): output writer.
    """
    super(CPIOArchiveFile, self).__init__(
        debug=debug, output_writer=output_writer)
    self._file_entries = None

    self.file_format = None
    self.size = None

  def _DebugPrintFileEntry(self, file_entry):
    """Prints file entry debug information.

    Args:
      file_entry (cpio_new_file_entry): file entry.
    """
    pass

  def _ReadFileEntry(self, file_object, file_offset):
    """Reads a file entry.

    Args:
      file_object (file): file-like object.
      file_offset (int): offset of the data relative to the start of
          the file-like object.

    Returns:
      CPIOArchiveFileEntry: a file entry.

    Raises:
      ParseError: if the file entry cannot be read.
    """
    pass

  def _ReadFileEntries(self, file_object):
    """Reads the file entries from the cpio archive.

    Args:
      file_object (file): file-like object.
    """
    pass

  def Close(self):
    """Closes the CPIO archive file."""
    pass

  def FileEntryExistsByPath(self, path):
    """Determines if file entry for a specific path exists.

    Args:
      path (str): path of the file entry.

    Returns:
      bool: True if the file entry exists.
    """
    pass

  def GetFileEntries(self, path_prefix=''):
    """Retrieves the file entries.

    Args:
      path_prefix (Optional[str]): path prefix.

    Yields:
      CPIOArchiveFileEntry: CPIO archive file entry.
    """
    pass

  def GetFileEntryByPath(self, path):
    """Retrieves a file entry for a specific path.

    Args:
      path (str): path of the file entry.

    Returns:
      CPIOArchiveFileEntry: CPIO archive file entry or None.
    """
    pass

  def ReadFileObject(self, file_object):
    """Reads binary data from a file-like object.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the format signature is not supported.
    """
    pass

    # TODO: print trailing data
