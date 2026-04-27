# -*- coding: utf-8 -*-
"""Time zone information files (TZif)."""

from dtfabric.runtime import data_maps as dtfabric_data_maps

from dtformats import data_format
from dtformats import errors


class TimeZoneInformationFile(data_format.BinaryDataFile):
  """Time zone information file (TZif).

  Attributes:
    format_version (int): format version.
  """

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric definition file.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile('tzif.yaml')

  # TODO: move path into structure.

  _FILE_SIGNATURE = b'TZif'

  def __init__(self, debug=False, output_writer=None):
    """Initializes a time zone information file.

    Args:
      debug (Optional[bool]): True if debug information should be written.
      output_writer (Optional[OutputWriter]): output writer.
    """
    super(TimeZoneInformationFile, self).__init__(
        debug=debug, output_writer=output_writer)
    self.format_version = None

  def _DebugPrintFileHeader(self, file_header):
    """Prints file header debug information.

    Args:
      file_header (tzif_file_header): file header.
    """
    pass

  def _DebugPrintTransitionTimeIndex(self, transition_time_index):
    """Prints transition time index debug information.

    Args:
      transition_time_index (tzif_transition_time_index): transition time index.
    """
    pass

  def _DebugPrintTransitionTimes(self, transition_times):
    """Prints transition times debug information.

    Args:
      transition_times (tzif_transition_times): transition times.
    """
    pass

  def _ReadFileHeader(self, file_object):
    """Reads a file header.

    Args:
      file_object (file): file-like object.

    Returns:
      tzif_file_header: a file header.

    Raises:
      ParseError: if the file header cannot be read.
    """
    pass

  def _ReadLeapSecondRecords(self, file_object, file_header):
    """Reads the lead second records.

    Args:
      file_object (file): file-like object.
      file_header (tzif_file_header): file header.

    Raises:
      ParseError: if the leap second records cannot be read.
    """
    pass

  def _ReadLocalTimeTypesTable(self, file_object, file_header):
    """Reads the local time types table.

    Args:
      file_object (file): file-like object.
      file_header (tzif_file_header): file header.

    Raises:
      ParseError: if the local time types table cannot be read.
    """
    pass

  def _ReadStandardTimeIndicators(self, file_object, file_header):
    """Reads the standard time indicators.

    Args:
      file_object (file): file-like object.
      file_header (tzif_file_header): file header.

    Raises:
      ParseError: if the standard time indicators cannot be read.
    """
    pass

  def _ReadTransitionTimeIndex(self, file_object, file_header):
    """Reads transition time index.

    Args:
      file_object (file): file-like object.
      file_header (tzif_file_header): file header.

    Raises:
      ParseError: if the transition time index cannot be read.
    """
    pass

  def _ReadTimeZoneAbbreviationStrings(self, file_object, file_header):
    """Reads time zone abbreviation strings.

    Args:
      file_object (file): file-like object.
      file_header (tzif_file_header): file header.

    Raises:
      ParseError: if the time zone abbreviation strings cannot be read.
    """
    pass

  def _ReadTimeZoneInformation32bit(self, file_object):
    """Reads 32-bit time zone information.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the 32-bit time zone information cannot be read.
    """
    pass

  def _ReadTimeZoneInformation64bit(self, file_object):
    """Reads 64-bit time zone information.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the 64-bit time zone information cannot be read.
    """
    pass

  def _ReadTransitionTimes32bit(self, file_object, file_header):
    """Reads 32-bit transition times.

    Args:
      file_object (file): file-like object.
      file_header (tzif_file_header): file header.

    Raises:
      ParseError: if the 32-bit transition times cannot be read.
    """
    pass

  def _ReadTransitionTimes64bit(self, file_object, file_header):
    """Reads 64-bit transition times.

    Args:
      file_object (file): file-like object.
      file_header (tzif_file_header): file header.

    Raises:
      ParseError: if the 64-bit transition times cannot be read.
    """
    pass

  def _ReadUTCTimeIndicators(self, file_object, file_header):
    """Reads the UTC time indicators.

    Args:
      file_object (file): file-like object.
      file_header (tzif_file_header): file header.

    Raises:
      ParseError: if the UTC time indicators cannot be read.
    """
    pass

  def ReadFileObject(self, file_object):
    """Reads a time zone information file-like object.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the file cannot be read.
    """
    pass
