# -*- coding: utf-8 -*-
"""Windows Restore Point change.log files."""

from dtfabric.runtime import data_maps as dtfabric_data_maps

from dtformats import data_format
from dtformats import errors


class ChangeLogEntry(object):
  """Windows Restore Point change log entry.

  Attributes:
    entry_type (int): entry type.
    entry_flags (int): entry flags.
    file_attribute_flags (int): file attribute flags.
    process_name (str): process name.
    sequence_number (int): sequence number.
  """

  def __init__(self):
    """Initializes a change log entry."""
    super(ChangeLogEntry, self).__init__()
    self.entry_type = None
    self.entry_flags = None
    self.file_attribute_flags = None
    self.process_name = None
    self.sequence_number = None


class RestorePointChangeLogFile(data_format.BinaryDataFile):
  """Windows Restore Point change.log file."""

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric definition file.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile('rp_change_log.yaml')

  # TODO: refactor rp_change_log_volume_path_record in more generic
  # string record

  _RECORD_SIGNATURE = 0xabcdef12

  # TODO: implement an item based lookup.
  LOG_ENTRY_FLAGS = {
      0x00000001: 'CHANGE_LOG_ENTRYFLAGS_TEMPPATH',
      0x00000002: 'CHANGE_LOG_ENTRYFLAGS_SECONDPATH',
      0x00000004: 'CHANGE_LOG_ENTRYFLAGS_ACLINFO',
      0x00000008: 'CHANGE_LOG_ENTRYFLAGS_DEBUGINFO',
      0x00000010: 'CHANGE_LOG_ENTRYFLAGS_SHORTNAME',
  }

  # TODO: implement an item based lookup.
  LOG_ENTRY_TYPES = {
      0x00000001: 'CHANGE_LOG_ENTRYTYPES_STREAMCHANGE',
      0x00000002: 'CHANGE_LOG_ENTRYTYPES_ACLCHANGE',
      0x00000004: 'CHANGE_LOG_ENTRYTYPES_ATTRCHANGE',
      0x00000008: 'CHANGE_LOG_ENTRYTYPES_STREAMOVERWRITE',
      0x00000010: 'CHANGE_LOG_ENTRYTYPES_FILEDELETE',
      0x00000020: 'CHANGE_LOG_ENTRYTYPES_FILECREATE',
      0x00000040: 'CHANGE_LOG_ENTRYTYPES_FILERENAME',
      0x00000080: 'CHANGE_LOG_ENTRYTYPES_DIRCREATE',
      0x00000100: 'CHANGE_LOG_ENTRYTYPES_DIRRENAME',
      0x00000200: 'CHANGE_LOG_ENTRYTYPES_DIRDELETE',
      0x00000400: 'CHANGE_LOG_ENTRYTYPES_MOUNTCREATE',
      0x00000800: 'CHANGE_LOG_ENTRYTYPES_MOUNTDELETE',
      0x00001000: 'CHANGE_LOG_ENTRYTYPES_VOLUMEERROR',
      0x00002000: 'CHANGE_LOG_ENTRYTYPES_STREAMCREATE',
      0x00010000: 'CHANGE_LOG_ENTRYTYPES_NOOPTIMIZE',
      0x00020000: 'CHANGE_LOG_ENTRYTYPES_ISDIR',
      0x00040000: 'CHANGE_LOG_ENTRYTYPES_ISNOTDIR',
      0x00080000: 'CHANGE_LOG_ENTRYTYPES_SIMULATEDELETE',
      0x00100000: 'CHANGE_LOG_ENTRYTYPES_INPRECREATE',
      0x00200000: 'CHANGE_LOG_ENTRYTYPES_OPENBYID',
  }

  def __init__(self, debug=False, output_writer=None):
    """Initializes a Windows Restore Point change.log file.

    Args:
      debug (Optional[bool]): True if debug information should be written.
      output_writer (Optional[OutputWriter]): output writer.
    """
    super(RestorePointChangeLogFile, self).__init__(
        debug=debug, output_writer=output_writer)
    self.entries = []
    self.volume_path = None

  def _DebugPrintChangeLogEntryRecord(self, change_log_entry_record):
    """Prints change log entry record debug information.

    Args:
      change_log_entry_record (rp_change_log_entry): change log entry record.
    """
    pass

  def _DebugPrintFileHeader(self, file_header):
    """Prints file header debug information.

    Args:
      file_header (rp_change_log_file_header): file header.
    """
    pass

  def _DebugPrintRecordHeader(self, record_header):
    """Prints record header debug information.

    Args:
      record_header (rp_change_log_record_header): record header.
    """
    pass

  def _ReadChangeLogEntries(self, file_object):
    """Reads the change log entries.

    Args:
      file_object (file): file-like object.
    """
    pass

  def _ReadChangeLogEntry(self, file_object):
    """Reads a change log entry.

    Args:
      file_object (file): file-like object.

    Returns:
      ChangeLogEntry: a change log entry.

    Raises:
      ParseError: if the change log entry cannot be read.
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

  def _ReadRecord(self, record_data, record_data_offset):
    """Reads a record.

    Args:
      record_data (bytes): record data.
      record_data_offset (int): record data offset relative to the start of
          the file-like object.

    Returns:
      int: record data size.

    Raises:
      ParseError: if the record cannot be read.
    """
    pass

  def _ReadVolumePath(self, record_data, volume_path_offset):
    """Reads the volume path.

    Args:
      record_data (bytes): record data.
      volume_path_offset (int): volume path offset relative to the start of
          the file-like object.

    Raises:
      ParseError: if the volume path cannot be read.
    """
    pass

  def ReadFileObject(self, file_object):
    """Reads a Windows Restore Point change.log file-like object.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the file cannot be read.
    """
    pass
