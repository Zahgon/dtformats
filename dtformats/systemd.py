# -*- coding: utf-8 -*-
"""Systemd journal files."""

from dtformats import data_format
from dtformats import errors


class SystemdJournalFile(data_format.BinaryDataFile):
  """Systemd journal file."""

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric and dtFormats definition files.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile('systemd.yaml')

  _DEBUG_INFORMATION = data_format.BinaryDataFile.ReadDebugInformationFile(
      'systemd.debug.yaml', custom_format_callbacks={
          'entry_items': '_FormatEntryItems',
          'entry_object_offsets': '_FormatEntryObjectOffsets',
          'object_flags': '_FormatIntegerAsObjectFlags',
          'object_type': '_FormatIntegerAsObjectType',
          'posix_time': '_FormatIntegerAsPosixTimeInMicroseconds',
          'signature': '_FormatStreamAsString'})

  _OBJECT_COMPRESSED_XZ = 1
  _OBJECT_COMPRESSED_LZ4 = 2

  _OBJECT_FLAGS = {
      1: 'OBJECT_COMPRESSED_XZ',
      2: 'OBJECT_COMPRESSED_LZ4'}

  _OBJECT_TYPE_UNUSED = 0
  _OBJECT_TYPE_DATA = 1
  _OBJECT_TYPE_FIELD = 2
  _OBJECT_TYPE_ENTRY = 3
  _OBJECT_TYPE_DATA_HASH_TABLE = 4
  _OBJECT_TYPE_FIELD_HASH_TABLE = 5
  _OBJECT_TYPE_ENTRY_ARRAY = 6
  _OBJECT_TYPE_TAG = 7

  _OBJECT_TYPES = {
      0: 'OBJECT_UNUSED',
      1: 'OBJECT_DATA',
      2: 'OBJECT_FIELD',
      3: 'OBJECT_ENTRY',
      4: 'OBJECT_DATA_HASH_TABLE',
      5: 'OBJECT_FIELD_HASH_TABLE',
      6: 'OBJECT_ENTRY_ARRAY',
      7: 'OBJECT_TAG'}

  _SUPPORTED_FILE_HEADER_SIZES = frozenset([208, 224, 240])

  _SUPPORTED_OBJECT_TYPES = frozenset([
      _OBJECT_TYPE_UNUSED,
      _OBJECT_TYPE_DATA,
      _OBJECT_TYPE_FIELD,
      _OBJECT_TYPE_ENTRY,
      _OBJECT_TYPE_DATA_HASH_TABLE,
      _OBJECT_TYPE_FIELD_HASH_TABLE,
      _OBJECT_TYPE_ENTRY_ARRAY,
      _OBJECT_TYPE_TAG])

  def __init__(self, debug=False, output_writer=None):
    """Initializes a systemd journal file.

    Args:
      debug (Optional[bool]): True if debug information should be written.
      output_writer (Optional[OutputWriter]): output writer.
    """
    super(SystemdJournalFile, self).__init__(
        debug=debug, output_writer=output_writer)
    self._format_version = None

  def _FormatEntryItems(self, entry_items):
    """Formats the entry items.

    Args:
      entry_items (list[systemd_journal_entry_item]): array of entry items.

    Returns:
      str: formatted entry items.
    """
    pass

  def _FormatEntryObjectOffsets(self, array_of_integers):
    """Formats the entry object offsets.

    Args:
      array_of_integers (list[int]): array of integers.

    Returns:
      str: array of integers formatted as entry object offsets.
    """
    pass

  def _FormatIntegerAsObjectFlags(self, integer):
    """Formats an integer as object flags .

    Args:
      integer (int): integer.

    Returns:
      str: integer formatted as object flags.
    """
    pass

  def _FormatIntegerAsObjectType(self, integer):
    """Formats an integer as an object type .

    Args:
      integer (int): integer.

    Returns:
      str: integer formatted as an object type.
    """
    pass

  def _ReadDataObject(self, file_object, file_offset):
    """Reads a data object.

    Args:
      file_object (file): file-like object.
      file_offset (int): offset of the data object relative to the start
          of the file-like object.

    Returns:
      systemd_journal_data_object: data object.

    Raises:
      ParseError: if the data object cannot be read.
    """
    pass

  def _ReadEntryArrayObject(self, file_object, file_offset):
    """Reads an entry array object.

    Args:
      file_object (file): file-like object.
      file_offset (int): offset of the entry array object relative to the start
          of the file-like object.

    Returns:
      systemd_journal_entry_array_object: entry array object.

    Raises:
      ParseError: if the entry array object cannot be read.
    """
    pass

  def _ReadEntryObject(self, file_object, file_offset):
    """Reads an entry object.

    Args:
      file_object (file): file-like object.
      file_offset (int): offset of the entry object relative to the start
          of the file-like object.

    Returns:
      systemd_journal_entry_object: entry object.

    Raises:
      ParseError: if the entry object cannot be read.
    """
    pass

  def _ReadFileHeader(self, file_object):
    """Reads the file header.

    Args:
      file_object (file): file-like object.

    Returns:
      systemd_journal_file_header: file header.

    Raises:
      ParseError: if the file header cannot be read.
    """
    pass

  def _ReadObjectHeader(self, file_object, file_offset):
    """Reads an object header.

    Args:
      file_object (file): file-like object.
      file_offset (int): offset of the object header relative to the start of
          the file-like object.

    Returns:
      systemd_journal_object_header: object header.

    Raises:
      ParseError: if the object header cannot be read.
    """
    pass

  def ReadFileObject(self, file_object):
    """Reads a Windows Task Scheduler job file-like object.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the file cannot be read.
    """
    pass
