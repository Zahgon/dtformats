# -*- coding: utf-8 -*-
"""USN change journal records."""

import os

from dtformats import data_format


class USNRecords(data_format.BinaryDataFile):
  """USN change journal records."""

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric and dtFormats definition files.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile('usn_journal.yaml')

  _DEBUG_INFORMATION = data_format.BinaryDataFile.ReadDebugInformationFile(
      'usn_journal.debug.yaml', custom_format_callbacks={
          'filetime': '_FormatIntegerAsFiletime'})

  _EMPTY_USN_RECORD_HEADER = bytes([0] * 60)

  def _ReadRecordV2(self, file_object):
    """Reads a version 2 USN record.

    Args:
      file_object (file): file-like object.

    Returns:
      tuple[usn_record_v2, int]: USN record and number of bytes read.

    Raises:
      ParseError: if the record cannot be read.
    """
    pass

  def ReadFileObject(self, file_object):
    """Reads a file-like object containing USN change journal records.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the file cannot be read.
    """
    pass

  def ReadRecords(self):
    """Reads USN change journal records.

    Yields:
      usn_record_v2: USN record.

    Raises:
      ParseError: if a record cannot be read.
    """
    pass
