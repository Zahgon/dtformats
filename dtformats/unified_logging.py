# -*- coding: utf-8 -*-
"""Apple Unified Logging and Activity Tracing files."""

import abc
import base64
import collections
import os
import re
import struct
import uuid

import lz4.block

from dfdatetime import posix_time as dfdatetime_posix_time

from dtfabric.runtime import data_maps as dtfabric_data_maps

from dtformats import darwin
from dtformats import data_format
from dtformats import errors


class DSCRange(object):
  """Shared-Cache Strings (dsc) range.

  Attributes:
    data_offset (int): offset of the string data.
    image_identifier (uuid.UUID): the image identifier.
    image_path (str): the image path.
    range_offset (int): the offset of the range.
    range_sizes (int): the size of the range.
    text_offset (int): the offset of the text.
    text_size (int): the size of the text.
    uuid_index (int): index of the dsc UUID.
  """

  def __init__(self):
    """Initializes a Shared-Cache Strings (dsc) range."""
    super(DSCRange, self).__init__()
    self.data_offset = None
    self.image_identifier = None
    self.image_path = None
    self.range_offset = None
    self.range_size = None
    self.text_offset = None
    self.text_size = None
    self.uuid_index = None


class DSCUUID(object):
  """Shared-Cache Strings (dsc) UUID.

  Attributes:
    image_identifier (uuid.UUID): the image identifier.
    image_path (str): the image path.
    text_offset (int): the offset of the text.
    text_size (int): the size of the text.
  """

  def __init__(self):
    """Initializes a Shared-Cache Strings (dsc) UUID."""
    super(DSCUUID, self).__init__()
    self.image_identifier = None
    self.image_path = None
    self.text_offset = None
    self.text_size = None


class ImageValues(object):
  """Image values.

  Attributes:
    identifier (uuid.UUID): the identifier.
    path (str): the path.
    string (str): the string.
    text_offset (int): the offset of the text.
  """

  def __init__(
      self, identifier=None, path=None, string=None, text_offset=None):
    """Initializes image values.

    Args:
      identifier (Optional[uuid.UUID]): the identifier.
      path (Optional[str]): the path.
      string (Optional[str]): the string.
      text_offset (Optional[int]): the offset of the text.
    """
    super(ImageValues, self).__init__()
    self._string_formatter = None
    self.identifier = identifier
    self.path = path
    self.string = string
    self.text_offset = text_offset

  def GetStringFormatter(self):
    """Retrieves a string formatter.

    Returns:
      StringFormatter: string formatter.
    """
    pass


class BacktraceFrame(object):
  """Backtrace frame.

  Attributes:
    image_identifier (str): image identifier, contains an UUID.
    image_offset (int): image offset.
  """

  def __init__(self):
    """Initializes a backtrace frame."""
    super(BacktraceFrame, self).__init__()
    self.image_identifier = None
    self.image_offset = None


class LogEntry(object):
  """Log entry.

  Attributes:
    activity_identifier (int): activity identifier.
    backtrace_frames (list[BacktraceFrame]): backtrace frames.
    boot_identifier (uuid.UUID): boot identifier.
    category (str): (sub system) category.
    creator_activity_identifier (int): creator activity identifier.
    event_message (str): event message.
    event_type (str): event type.
    format_string (str): format string.
    loss_count (int): number of message lost.
    loss_end_mach_timestamp (int): Mach timestamp of the end of the message
        loss.
    loss_end_timestamp (int): timestamp of the end of the message loss, in
        number of nanoseconds since January 1, 1970 00:00:00.000000000
    loss_start_mach_timestamp (int): Mach timestamp of the start of the message
        loss.
    loss_start_timestamp (int): timestamp of the start of the message loss, in
        number of nanoseconds since January 1, 1970 00:00:00.000000000
    mach_timestamp (int): Mach timestamp.
    message_type (str): message type.
    parent_activity_identifier (int): parent activity identifier.
    process_identifier (int): process identifier (PID).
    process_image_identifier (uuid.UUID): process image identifier.
    process_image_path (str): path of the process image.
    sender_image_identifier (uuid.UUID): (sender) image identifier.
    sender_image_path (str): path of the (sender) image.
    sender_program_counter (int): (sender) program counter.
    signpost_identifier (int): signpost identifier.
    signpost_name (str): signpost name.
    signpost_scope (str): signpost scope.
    signpost_type (str): signpost type.
    sub_system (str): sub system.
    thread_identifier (int): thread identifier.
    timestamp (int): number of nanoseconds since January 1, 1970
        00:00:00.000000000.
    time_zone_name (str): name of the time zone.
    trace_identifier (int): trace identifier.
    ttl (int): Time to live (TTL) value.
  """

  def __init__(self):
    """Initializes a log entry."""
    super(LogEntry, self).__init__()
    self.activity_identifier = None
    self.backtrace_frames = None
    self.boot_identifier = None
    self.category = None
    self.creator_activity_identifier = None
    self.event_message = None
    self.event_type = None
    self.format_string = None
    self.loss_count = None
    self.loss_end_mach_timestamp = None
    self.loss_end_timestamp = None
    self.loss_start_mach_timestamp = None
    self.loss_start_timestamp = None
    self.mach_timestamp = None
    self.message_type = None
    self.parent_activity_identifier = None
    self.process_identifier = None
    self.process_image_identifier = None
    self.process_image_path = None
    self.sender_image_identifier = None
    self.sender_image_path = None
    self.sender_program_counter = None
    self.signpost_identifier = None
    self.signpost_name = None
    self.signpost_scope = None
    self.signpost_type = None
    self.sub_system = None
    self.thread_identifier = None
    self.timestamp = None
    self.time_zone_name = None
    self.trace_identifier = None
    self.ttl = None

  # This method is necessary for heap sort.
  def __lt__(self, other):
    """Compares if the log entry is less than the other.

    Events are compared by timestamp.

    Args:
      other (LogEntry): log entry to compare to.

    Returns:
      bool: True if the log entry is less than the other.
    """
    return self.timestamp < other.timestamp


class FormatStringOperator(object):
  """Format string operator.

  Attributes:
    flags (str): flags.
    precision (str): precision.
    specifier (str): conversion specifier.
    width (str): width.
  """

  _PYTHON_SPECIFIERS = {
      '@': 's',
      'a': 'f',
      'A': 'f',
      'C': 'c',
      'D': 'd',
      'i': 'd',
      'm': 'd',
      'O': 'o',
      'p': 'x',
      'P': 's',
      'S': 's',
      'u': 'd',
      'U': 'd'}

  def __init__(self, flags=None, precision=None, specifier=None, width=None):
    """Initializes a format string operator.

    Args:
      flags (Optional[str]): flags.
      precision (Optional[str]): precision.
      specifier (Optional[str]): conversion specifier.
      width (Optional[str]): width.
    """
    super(FormatStringOperator, self).__init__()
    self._format_string = None
    self.flags = flags
    self.precision = precision
    self.specifier = specifier
    self.width = width

  def GetPythonFormatString(self):
    """Retrieves the Python format string.

    Returns:
      str: Python format string.
    """
    pass


class StringFormatter(object):
  """String formatter."""

  _DECODERS_TO_IGNORE = (
      '',
      'bluetooth:OI_STATUS',
      'private',
      'public',
      'sensitive',
      'xcode:size-in-bytes')

  _ESCAPE_REGEX = re.compile(r'([{}])')

  _INTERNAL_DECODERS = {
      '@': 'internal:s',
      'a': 'internal:f',
      'A': 'internal:f',
      'c': 'internal:u',
      'd': 'internal:i',
      'D': 'internal:i',
      'e': 'internal:f',
      'E': 'internal:f',
      'f': 'internal:f',
      'F': 'internal:f',
      'g': 'internal:f',
      'G': 'internal:f',
      'i': 'internal:i',
      'm': 'internal:m',
      'o': 'internal:u',
      'O': 'internal:u',
      'p': 'internal:u',
      'P': 'internal:s',
      's': 'internal:s',
      'u': 'internal:u',
      'U': 'internal:u',
      'x': 'internal:u',
      'X': 'internal:u'}

  _OPERATOR_REGEX = re.compile(
      r'(%'
      r'(?:\{([^\}]{1,128})\})?'         # Optional value type decoder.
      r'([-+0 #]{0,5})'                  # Optional flags.
      r'([0-9]+|[*])?'                   # Optional width.
      r'(\.(?:|[0-9]+|[*]))?'            # Optional precision.
      r'(?:h|hh|j|l|ll|L|t|q|z)?'        # Optional length modifier.
      r'([@aAcCdDeEfFgGimnoOpPsSuUxX])'  # Conversion specifier.
      r'|%%)')

  def __init__(self):
    """Initializes a string formatter."""
    super(StringFormatter, self).__init__()
    self._decoders = []
    self._format_string = None
    self._operators = []

  def FormatString(self, values):
    """Formats the string.

    Args:
      values (list[str]): values.

    Returns:
      str: formatted string.
    """
    pass

  def GetDecoderNamesByIndex(self, value_index):
    """Retrieves the decoder names of a specific value.

    Args:
      value_index (int): value index.

    Returns:
      list[str]: decoder names.
    """
    pass

  def GetFormatStringOperator(self, value_index):
    """Retrieves the format string operator of a specific value.

    Args:
      value_index (int): value index.

    Returns:
      FormatStringOperator: format string operator or None if not available.
    """
    pass

  def ParseFormatString(self, format_string):
    """Parses an Unified Logging format string.

    Args:
      format_string (str): Unified Logging format string.
    """
    pass


class BaseFormatStringDecoder(object):
  """Format string decoder interface."""

  @abc.abstractmethod
  def FormatValue(self, value, format_string_operator=None):
    """Formats a value.

    Args:
      value (bytes): value.
      format_string_operator (Optional[FormatStringOperator]): format string
          operator.

    Returns:
      str: formatted value.
    """


class BooleanFormatStringDecoder(BaseFormatStringDecoder):
  """Boolean value format string decoder."""

  def __init__(self, false_value='false', true_value='true'):
    """Initializes a boolean value format string decoder.

    Args:
      false_value (Optional[str]): value that represents False.
      true_value (Optional[str]): value that represents True.
    """
    super(BooleanFormatStringDecoder, self).__init__()
    self._false_value = false_value
    self._true_value = true_value

  def FormatValue(self, value, format_string_operator=None):
    """Formats a boolean value.

    Args:
      value (bytes): boolean value.
      format_string_operator (Optional[FormatStringOperator]): format string
          operator.

    Returns:
      str: formatted boolean value.
    """
    pass


class DateTimeInSecondsFormatStringDecoder(BaseFormatStringDecoder):
  """Date and time value in seconds format string decoder."""

  def FormatValue(self, value, format_string_operator=None):
    """Formats a date and time value in seconds.

    Args:
      value (bytes): timestamp that contains the number of seconds since
          1970-01-01 00:00:00.
      format_string_operator (Optional[FormatStringOperator]): format string
          operator.

    Returns:
      str: formatted date and time value in seconds.
    """
    pass


class ErrorCodeFormatStringDecoder(BaseFormatStringDecoder):
  """Error code format string decoder."""

  def FormatValue(self, value, format_string_operator=None):
    """Formats an error code value.

    Args:
      value (bytes): error code value.
      format_string_operator (Optional[FormatStringOperator]): format string
          operator.

    Returns:
      str: formatted error code value.
    """
    pass


class ExtendedErrorCodeFormatStringDecoder(BaseFormatStringDecoder):
  """Extended error code format string decoder."""

  def FormatValue(self, value, format_string_operator=None):
    """Formats an error code value.

    Args:
      value (bytes): error code value.
      format_string_operator (Optional[FormatStringOperator]): format string
          operator.

    Returns:
      str: formatted error code value.
    """
    pass


class FileModeFormatStringDecoder(BaseFormatStringDecoder):
  """File mode format string decoder."""

  _FILE_TYPES = {
      0x1000: 'p',
      0x2000: 'c',
      0x4000: 'd',
      0x6000: 'b',
      0xa000: 'l',
      0xc000: 's'}

  def FormatValue(self, value, format_string_operator=None):
    """Formats a file mode value.

    Args:
      value (bytes): file mode value.
      format_string_operator (Optional[FormatStringOperator]): format string
          operator.

    Returns:
      str: formatted file mode value.
    """
    pass


class FloatingPointFormatStringDecoder(BaseFormatStringDecoder):
  """Floating-point value format string decoder."""

  def FormatValue(self, value, format_string_operator=None):
    """Formats a floating-point value.

    Args:
      value (bytes): floating-point value.
      format_string_operator (Optional[FormatStringOperator]): format string
          operator.

    Returns:
      str: formatted floating-point value.
    """
    pass


class IPv4FormatStringDecoder(BaseFormatStringDecoder):
  """IPv4 value format string decoder."""

  def FormatValue(self, value, format_string_operator=None):
    """Formats an IPv4 value.

    Args:
      value (bytes): IPv4 value.
      format_string_operator (Optional[FormatStringOperator]): format string
          operator.

    Returns:
      str: formatted IPv4 value.
    """
    pass


class IPv6FormatStringDecoder(BaseFormatStringDecoder):
  """IPv6 value format string decoder."""

  def FormatValue(self, value, format_string_operator=None):
    """Formats an IPv6 value.

    Args:
      value (bytes): IPv6 value.
      format_string_operator (Optional[FormatStringOperator]): format string
          operator.

    Returns:
      str: formatted IPv6 value.
    """
    pass


class BaseLocationStructureFormatStringDecoder(
    BaseFormatStringDecoder, data_format.BinaryDataFormat):
  """Shared functionality for location structure format string decoders."""

  # pylint: disable=abstract-method

  def _FormatStructure(self, structure, value_mappings):
    """Formats a structure.

    Args:
      structure (object): structure object to format.
      value_mappings (tuple[str, str]): mappings of output values to structure
          values.

    Return:
      str: formatted structure.
    """
    pass


class LocationClientManagerStateFormatStringDecoder(
    BaseLocationStructureFormatStringDecoder):
  """Location client manager state format string decoder."""

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric definition file.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile(
      'macos_core_location.yaml')

  _VALUE_MAPPINGS = [
      ('locationRestricted', 'location_restricted'),
      ('locationServicesEnabledStatus', 'location_enabled_status')]

  def FormatValue(self, value, format_string_operator=None):
    """Formats a location client manager state value.

    Args:
      value (bytes): location client manager state value.
      format_string_operator (Optional[FormatStringOperator]): format string
          operator.

    Returns:
      str: formatted location client manager state value.
    """
    pass


class LocationLocationManagerStateFormatStringDecoder(
    BaseLocationStructureFormatStringDecoder):
  """Location location manager state format string decoder."""

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric definition file.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile(
      'macos_core_location.yaml')

  _VALUE_MAPPINGS = [
      ('previousAuthorizationStatusValid',
       'previous_authorization_status_valid'),
      ('paused', 'paused'),
      ('requestingLocation', 'requesting_location'),
      ('updatingVehicleSpeed', 'updating_vehicle_speed'),
      ('desiredAccuracy', 'desired_accuracy'),
      ('allowsBackgroundLocationUpdates', 'allows_background_location_updates'),
      ('dynamicAccuracyReductionEnabled', 'dynamic_accuracy_reduction_enabled'),
      ('distanceFilter', 'distance_filter'),
      ('allowsLocationPrompts', 'allows_location_prompts'),
      ('activityType', 'activity_type'),
      ('groundAltitudeEnabled', 'ground_altitude_enabled'),
      ('pausesLocationUpdatesAutomatially',
       'pauses_location_updates_automatially'),
      ('fusionInfoEnabled', 'fusion_information_enabled'),
      ('isAuthorizedForWidgetUpdates', 'is_authorized_for_widget_updates'),
      ('updatingVehicleHeading', 'updating_vehicle_heading'),
      ('batchingLocation', 'batching_location'),
      ('showsBackgroundLocationIndicator',
       'shows_background_location_indicator'),
      ('updatingLocation', 'updating_location'),
      ('requestingRanging', 'requesting_ranging'),
      ('updatingHeading', 'updating_heading'),
      ('previousAuthorizationStatus', 'previous_authorization_status'),
      ('allowsMapCorrection', 'allows_map_correction'),
      ('matchInfoEnabled', 'match_information_enabled'),
      ('allowsAlteredAccessoryLoctions', 'allows_altered_accessory_location'),
      ('updatingRanging', 'updating_ranging'),
      ('limitsPrecision', 'limits_precision'),
      ('courtesyPromptNeeded', 'courtesy_prompt_needed'),
      ('headingFilter', 'heading_filter')]

  def FormatValue(self, value, format_string_operator=None):
    """Formats a location location manager state value.

    Args:
      value (bytes): location location manager state value.
      format_string_operator (Optional[FormatStringOperator]): format string
          operator.

    Returns:
      str: formatted location location manager state value.
    """
    pass


class LocationClientAuthorizationStatusFormatStringDecoder(
    BaseFormatStringDecoder):
  """Location client authorization status format string decoder."""

  _VALUES = {
      0: 'Not Determined',
      1: 'Restricted',
      2: 'Denied',
      3: 'Authorized Always',
      4: 'Authorized When In Use'}

  def FormatValue(self, value, format_string_operator=None):
    """Formats a client authorization status value.

    Args:
      value (bytes): client authorization status value.
      format_string_operator (Optional[FormatStringOperator]): format string
          operator.

    Returns:
      str: formatted client authorization status value.
    """
    pass


class LocationEscapeOnlyFormatStringDecoder(BaseFormatStringDecoder):
  """Location escape only format string decoder."""

  def FormatValue(self, value, format_string_operator=None):
    """Formats a location value.

    Args:
      value (bytes): location value.
      format_string_operator (Optional[FormatStringOperator]): format string
          operator.

    Returns:
      str: formatted location value.
    """
    pass


class LocationSQLiteResultFormatStringDecoder(BaseFormatStringDecoder):
  """Location SQLite result format string decoder."""

  _SQLITE_RESULTS = {
      0: 'SQLITE_OK',
      1: 'SQLITE_ERROR',
      2: 'SQLITE_INTERNAL',
      3: 'SQLITE_PERM',
      4: 'SQLITE_ABORT',
      5: 'SQLITE_BUSY',
      6: 'SQLITE_LOCKED',
      7: 'SQLITE_NOMEM',
      8: 'SQLITE_READONLY',
      9: 'SQLITE_INTERRUPT',
      10: 'SQLITE_IOERR',
      11: 'SQLITE_CORRUPT',
      12: 'SQLITE_NOTFOUND',
      13: 'SQLITE_FULL',
      14: 'SQLITE_CANTOPEN',
      15: 'SQLITE_PROTOCOL',
      16: 'SQLITE_EMPTY',
      17: 'SQLITE_SCHEMA',
      18: 'SQLITE_TOOBIG',
      19: 'SQLITE_CONSTRAINT',
      20: 'SQLITE_MISMATCH',
      21: 'SQLITE_MISUSE',
      22: 'SQLITE_NOLFS',
      23: 'SQLITE_AUTH',
      24: 'SQLITE_FORMAT',
      25: 'SQLITE_RANGE',
      26: 'SQLITE_NOTADB',
      27: 'SQLITE_NOTICE',
      28: 'SQLITE_WARNING',
      100: 'SQLITE_ROW',
      101: 'SQLITE_DONE',
      266: 'SQLITE IO ERR READ'}

  def FormatValue(self, value, format_string_operator=None):
    """Formats a SQLite result value.

    Args:
      value (bytes): SQLite result.
      format_string_operator (Optional[FormatStringOperator]): format string
          operator.

    Returns:
      str: formatted SQLite result value.
    """
    pass


class MaskHashFormatStringDecoder(BaseFormatStringDecoder):
  """Mask hash format string decoder."""

  def FormatValue(self, value, format_string_operator=None):
    """Formats a value as a mask hash.

    Args:
      value (bytes): value.
      format_string_operator (Optional[FormatStringOperator]): format string
          operator.

    Returns:
      str: formatted value as a mask hash.
    """
    pass


class BaseMDNSDNSStructureFormatStringDecoder(
    BaseFormatStringDecoder, data_format.BinaryDataFormat):
  """Shared functionality for mDNS DNS structure format string decoders."""

  # pylint: disable=abstract-method

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric definition file.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile('macos_mdns.yaml')

  # Note that the flag names have a specific formatting order.
  _FLAG_NAMES = [
      (0x0400, 'AA'),  # Authoritative Answer
      (0x0200, 'TC'),  # Truncated Response
      (0x0100, 'RD'),  # Recursion Desired
      (0x0080, 'RA'),  # Recursion Available
      (0x0020, 'AD'),  # Authentic Data
      (0x0010, 'CD')]  # Checking Disabled

  _OPERATION_BITMASK = 0x7800

  _OPERATION_NAMES = {
      0: 'Query',
      1: 'IQuery',
      2: 'Status',
      3: 'Unassigned',
      4: 'Notify',
      5: 'Update',
      6: 'DSO'}

  _RESPONSE_CODE_BITMASK = 0x000f

  _RESPONSE_CODES = {
      0: 'NoError',
      1: 'FormErr',
      2: 'ServFail',
      3: 'NXDomain',
      4: 'NotImp',
      5: 'Refused',
      6: 'YXDomain',
      7: 'YXRRSet',
      8: 'NXRRSet',
      9: 'NotAuth',
      10: 'NotZone',
      11: 'DSOTypeNI'}

  _RESPONSE_OR_QUERY_BITMASK = 0x8000

  def _FormatFlags(self, flags):
    """Formats the flags value.

    Args:
      flags (int): flags

    Returns:
      str: formatted flags value.
    """
    pass


class MDNSDNSCountersFormatStringDecoder(
    BaseMDNSDNSStructureFormatStringDecoder):
  """mDNS DNS counters format string decoder."""

  def FormatValue(self, value, format_string_operator=None):
    """Formats a mDNS DNS counters value.

    Args:
      value (bytes): mDNS DNS counters value.
      format_string_operator (Optional[FormatStringOperator]): format string
          operator.

    Returns:
      str: formatted mDNS DNS counters value.
    """
    pass


class MDNSDNSHeaderFormatStringDecoder(BaseMDNSDNSStructureFormatStringDecoder):
  """mDNS DNS header format string decoder."""

  def FormatValue(self, value, format_string_operator=None):
    """Formats a mDNS DNS header value.

    Args:
      value (bytes): mDNS DNS header value.
      format_string_operator (Optional[FormatStringOperator]): format string
          operator.

    Returns:
      str: formatted mDNS DNS header value.
    """
    pass


class MDNSDNSIdentifierAndFlagsFormatStringDecoder(
    BaseMDNSDNSStructureFormatStringDecoder):
  """mDNS DNS identifier and flags string decoder."""

  def FormatValue(self, value, format_string_operator=None):
    """Formats a mDNS DNS identifier and flags value.

    Args:
      value (bytes): mDNS DNS identifier and flags value.
      format_string_operator (Optional[FormatStringOperator]): format string
          operator.

    Returns:
      str: formatted mDNS DNS identifier and flags value.
    """
    pass


class MDNSProtocolFormatStringDecoder(BaseFormatStringDecoder):
  """mDNS protocol format string decoder."""

  _PROTOCOLS = {
      1: 'UDP',
      2: 'TCP',
      4: 'HTTPS'}

  def FormatValue(self, value, format_string_operator=None):
    """Formats a mDNS protocol value.

    Args:
      value (bytes): mDNS protocol value.
      format_string_operator (Optional[FormatStringOperator]): format string
          operator.

    Returns:
      str: formatted mDNS protocol value.
    """
    pass


class MDNSReasonFormatStringDecoder(BaseFormatStringDecoder):
  """mDNS reason format string decoder."""

  _REASONS = {
      1: 'no-data',
      2: 'nxdomain',
      3: 'query-suppressed',
      4: 'no-dns-service',
      5: 'server error'}

  def FormatValue(self, value, format_string_operator=None):
    """Formats a mDNS reason value.

    Args:
      value (bytes): mDNS reason value.
      format_string_operator (Optional[FormatStringOperator]): format string
          operator.

    Returns:
      str: formatted mDNS reason value.
    """
    pass


class MDNSResourceRecordTypeFormatStringDecoder(BaseFormatStringDecoder):
  """mDNS resource record type format string decoder."""

  _RECORD_TYPES = {
      1: 'A',
      2: 'NS',
      5: 'CNAME',
      6: 'SOA',
      12: 'PTR',
      13: 'HINFO',
      15: 'MX',
      16: 'TXT',
      17: 'RP',
      18: 'AFSDB',
      24: 'SIG',
      25: 'KEY',
      28: 'AAAA',
      29: 'LOC',
      33: 'SRV',
      35: 'NAPTR',
      36: 'KX',
      37: 'CERT',
      39: 'DNAME',
      42: 'APL',
      43: 'DS',
      44: 'SSHFP',
      45: 'IPSECKEY',
      46: 'RRSIG',
      47: 'NSEC',
      48: 'DNSKEY',
      49: 'DHCID',
      50: 'NSEC3',
      51: 'NSEC3PARAM',
      52: 'TLSA',
      53: 'SMIMEA',
      55: 'HIP',
      59: 'CDS',
      60: 'CDNSKEY',
      61: 'OPENPGPKEY',
      62: 'CSYNC',
      63: 'ZONEMD',
      64: 'SVCB',
      65: 'HTTPS',
      108: 'EUI48',
      109: 'EUI64',
      249: 'TKEY',
      250: 'TSIG',
      256: 'URI',
      257: 'CAA',
      32768: 'TA',
      32769: 'DLV'}

  def FormatValue(self, value, format_string_operator=None):
    """Formats a mDNS resource record type value.

    Args:
      value (bytes): mDNS resource record type value.
      format_string_operator (Optional[FormatStringOperator]): format string
          operator.

    Returns:
      str: formatted mDNS resource record type value.
    """
    pass


class OpenDirectoryErrorFormatStringDecoder(BaseFormatStringDecoder):
  """Open Directory error format string decoder."""

  _ERROR_CODES = {
      0: 'ODNoError',
      2: 'Not Found',
      1000: 'ODErrorSessionLocalOnlyDaemonInUse',
      1001: 'ODErrorSessionNormalDaemonInUse',
      1002: 'ODErrorSessionDaemonNotRunning',
      1003: 'ODErrorSessionDaemonRefused',
      1100: 'ODErrorSessionProxyCommunicationError',
      1101: 'ODErrorSessionProxyVersionMismatch',
      1102: 'ODErrorSessionProxyIPUnreachable',
      1103: 'ODErrorSessionProxyUnknownHost',
      2000: 'ODErrorNodeUnknownName',
      2001: 'ODErrorNodeUnknownType',
      2002: 'ODErrorNodeDisabled',
      2100: 'ODErrorNodeConnectionFailed',
      2200: 'ODErrorNodeUnknownHost',
      3000: 'ODErrorQuerySynchronize',
      3100: 'ODErrorQueryInvalidMatchType',
      3101: 'ODErrorQueryUnsupportedMatchType',
      3102: 'ODErrorQueryTimeout',
      4000: 'ODErrorRecordReadOnlyNode',
      4001: 'ODErrorRecordPermissionError',
      4100: 'ODErrorRecordParameterError',
      4101: 'ODErrorRecordInvalidType',
      4102: 'ODErrorRecordAlreadyExists',
      4103: 'ODErrorRecordTypeDisabled',
      4104: 'ODErrorRecordNoLongerExists',
      4200: 'ODErrorRecordAttributeUnknownType',
      4201: 'ODErrorRecordAttributeNotFound',
      4202: 'ODErrorRecordAttributeValueSchemaError',
      4203: 'ODErrorRecordAttributeValueNotFound',
      5000: 'ODErrorCredentialsInvalid',
      5001: 'ODErrorCredentialsInvalidComputer',
      5100: 'ODErrorCredentialsMethodNotSupported',
      5101: 'ODErrorCredentialsNotAuthorized',
      5102: 'ODErrorCredentialsParameterError',
      5103: 'ODErrorCredentialsOperationFailed',
      5200: 'ODErrorCredentialsServerUnreachable',
      5201: 'ODErrorCredentialsServerNotFound',
      5202: 'ODErrorCredentialsServerError',
      5203: 'ODErrorCredentialsServerTimeout',
      5204: 'ODErrorCredentialsContactPrimary',
      5205: 'ODErrorCredentialsServerCommunicationError',
      5300: 'ODErrorCredentialsAccountNotFound',
      5301: 'ODErrorCredentialsAccountDisabled',
      5302: 'ODErrorCredentialsAccountExpired',
      5303: 'ODErrorCredentialsAccountInactive',
      5304: 'ODErrorCredentialsAccountTemporarilyLocked',
      5305: 'ODErrorCredentialsAccountLocked',
      5400: 'ODErrorCredentialsPasswordExpired',
      5401: 'ODErrorCredentialsPasswordChangeRequired',
      5402: 'ODErrorCredentialsPasswordQualityFailed',
      5403: 'ODErrorCredentialsPasswordTooShort',
      5404: 'ODErrorCredentialsPasswordTooLong',
      5405: 'ODErrorCredentialsPasswordNeedsLetter',
      5406: 'ODErrorCredentialsPasswordNeedsDigit',
      5407: 'ODErrorCredentialsPasswordChangeTooSoon',
      5408: 'ODErrorCredentialsPasswordUnrecoverable',
      5500: 'ODErrorCredentialsInvalidLogonHours',
      6000: 'ODErrorPolicyUnsupported',
      6001: 'ODErrorPolicyOutOfRange',
      10000: 'ODErrorPluginOperationNotSupported',
      10001: 'ODErrorPluginError',
      10002: 'ODErrorDaemonError',
      10003: 'ODErrorPluginOperationTimeout'}

  def FormatValue(self, value, format_string_operator=None):
    """Formats an Open Directory error value.

    Args:
      value (bytes): Open Directory error value.
      format_string_operator (Optional[FormatStringOperator]): format string
          operator.

    Returns:
      str: formatted Open Directory error value.
    """
    pass


class OpenDirectoryMembershipDetailsFormatStringDecoder(
    BaseFormatStringDecoder, data_format.BinaryDataFormat):
  """Open Directory membership details format string decoder."""

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric definition file.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile(
      'macos_open_directory.yaml')

  _TYPES = {
      0x23: ('user', 'membership_details_with_identifier'),
      0x24: ('user', 'membership_details_with_name'),
      0x44: ('group', 'membership_details_with_name'),
      0xa0: ('user', 'membership_details_with_name'),
      0xa3: ('user', 'membership_details_with_identifier'),
      0xa4: ('user', 'membership_details_with_name'),
      0xc3: ('group', 'membership_details_with_identifier')}

  def FormatValue(self, value, format_string_operator=None):
    """Formats an Open Directory membership details value.

    Args:
      value (bytes): Open Directory membership details value.
      format_string_operator (Optional[FormatStringOperator]): format string
          operator.

    Returns:
      str: formatted Open Directory membership details value.
    """
    pass


class OpenDirectoryMembershipTypeFormatStringDecoder(BaseFormatStringDecoder):
  """Open Directory membership type format string decoder."""

  _TYPES = {
      0: 'UID',
      1: 'GID',
      3: 'SID',
      4: 'Username',
      5: 'Groupname',
      6: 'UUID',
      7: 'GROUP NFS',
      8: 'USER NFS',
      10: 'GSS EXPORT NAME',
      11: 'X509 DN',
      12: 'KERBEROS'}

  def FormatValue(self, value, format_string_operator=None):
    """Formats an Open Directory membership type value.

    Args:
      value (bytes): Open Directory membership type value.
      format_string_operator (Optional[FormatStringOperator]): format string
          operator.

    Returns:
      str: formatted Open Directory membership type value.
    """
    pass


class SignedIntegerFormatStringDecoder(BaseFormatStringDecoder):
  """Signed integer value format string decoder."""

  def FormatValue(self, value, format_string_operator=None):
    """Formats a signed integer value.

    Args:
      value (bytes): signed integer value.
      format_string_operator (Optional[FormatStringOperator]): format string
          operator.

    Returns:
      str: formatted signed integer value.
    """
    pass


class SignpostDescriptionAttributeFormatStringDecoder(BaseFormatStringDecoder):
  """Signpost description attribute value format string decoder."""

  def _GetStringValue(self, value, format_string_operator=None):
    """Retrieves the values as a string.

    Args:
      value (bytes): Signpost value.
      format_string_operator (Optional[FormatStringOperator]): format string
          operator.

    Returns:
      str: formatted Signpost value.
    """
    pass

  def FormatValue(self, value, format_string_operator=None):
    """Formats a Signpost description attribute value.

    Args:
      value (bytes): Signpost description attribute value.
      format_string_operator (Optional[FormatStringOperator]): format string
          operator.

    Returns:
      str: formatted Signpost description attribute value.
    """
    pass


class SignpostDescriptionTimeFormatStringDecoder(BaseFormatStringDecoder):
  """Signpost description time value format string decoder."""

  def __init__(self, time='begin'):
    """Initializes a Signpost description time value format string decoder.

    Args:
      time (Optional[str]): Signpost description time.
    """
    super(SignpostDescriptionTimeFormatStringDecoder, self).__init__()
    self._time = time

  def FormatValue(self, value, format_string_operator=None):
    """Formats a Signpost description time value.

    Args:
      value (bytes): Signpost description time value.
      format_string_operator (Optional[FormatStringOperator]): format string
          operator.

    Returns:
      str: formatted Signpost description time value.
    """
    pass


class SignpostTelemetryNumberFormatStringDecoder(BaseFormatStringDecoder):
  """Signpost telemetry number value format string decoder."""

  def __init__(self, number=1):
    """Initializes a Signpost telemetry number value format string decoder.

    Args:
      number (Optional[int]): Signpost telemetry number.
    """
    super(SignpostTelemetryNumberFormatStringDecoder, self).__init__()
    self._number = number

  def _GetStringValue(self, value, format_string_operator=None):
    """Retrieves the values as a string.

    Args:
      value (bytes): Signpost value.
      format_string_operator (Optional[FormatStringOperator]): format string
          operator.

    Returns:
      str: formatted Signpost value.
    """
    pass

  def FormatValue(self, value, format_string_operator=None):
    """Formats a Signpost telemetry number value.

    Args:
      value (bytes): Signpost telemetry number value.
      format_string_operator (Optional[FormatStringOperator]): format string
          operator.

    Returns:
      str: formatted Signpost telemetry number value.
    """
    pass


class SignpostTelemetryStringFormatStringDecoder(BaseFormatStringDecoder):
  """Signpost telemetry string value format string decoder."""

  def __init__(self, number=1):
    """Initializes a Signpost telemetry string value format string decoder.

    Args:
      number (Optional[int]): Signpost telemetry number.
    """
    super(SignpostTelemetryStringFormatStringDecoder, self).__init__()
    self._number = number

  def FormatValue(self, value, format_string_operator=None):
    """Formats a Signpost telemetry string value.

    Args:
      value (bytes): Signpost telemetry string value.
      format_string_operator (Optional[FormatStringOperator]): format string
          operator.

    Returns:
      str: formatted Signpost telemetry string value.
    """
    pass


class SocketAddressFormatStringDecoder(BaseFormatStringDecoder):
  """Socket address value format string decoder."""

  def FormatValue(self, value, format_string_operator=None):
    """Formats a socket address value.

    Args:
      value (bytes): socket address value.
      format_string_operator (Optional[FormatStringOperator]): format string
          operator.

    Returns:
      str: formatted socket address value.
    """
    pass


class StringFormatStringDecoder(BaseFormatStringDecoder):
  """String value format string decoder."""

  def FormatValue(self, value, format_string_operator=None):
    """Formats a string value.

    Args:
      value (bytes): string value.
      format_string_operator (Optional[FormatStringOperator]): format string
          operator.

    Returns:
      str: formatted string value.
    """
    pass


class UnsignedIntegerFormatStringDecoder(BaseFormatStringDecoder):
  """Unsigned integer value format string decoder."""

  def FormatValue(self, value, format_string_operator=None):
    """Formats an unsigned integer value.

    Args:
      value (bytes): unsigned integer value.
      format_string_operator (Optional[FormatStringOperator]): format string
          operator.

    Returns:
      str: formatted unsigned integer value.
    """
    pass


class UUIDFormatStringDecoder(BaseFormatStringDecoder):
  """UUID value format string decoder."""

  def FormatValue(self, value, format_string_operator=None):
    """Formats an UUID value.

    Args:
      value (bytes): UUID value.
      format_string_operator (Optional[FormatStringOperator]): format string
          operator.

    Returns:
      str: formatted UUID value.
    """
    pass


class WindowsNTSecurityIdentifierFormatStringDecoder(
    BaseFormatStringDecoder, data_format.BinaryDataFormat):
  """Windows NT security identifier (SID) format string decoder."""

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric definition file.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile('windows_nt.yaml')

  def FormatValue(self, value, format_string_operator=None):
    """Formats a Windows NT security identifier (SID) value.

    Args:
      value (bytes): Windows NT security identifier (SID) value.
      format_string_operator (Optional[FormatStringOperator]): format string
          operator.

    Returns:
      str: formatted Windows NT security identifier (SID) value.
    """
    pass


class DSCFile(data_format.BinaryDataFile):
  """Shared-Cache Strings (dsc) file.

  Attributes:
    ranges (list[DSCRange]): the ranges.
    uuids (list[DSCUUID]): the UUIDs.
  """

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric and dtFormats definition files.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile('aul_dsc.yaml')

  _DEBUG_INFORMATION = data_format.BinaryDataFile.ReadDebugInformationFile(
      'aul_dsc.debug.yaml', custom_format_callbacks={
          'signature': '_FormatStreamAsString'})

  _SUPPORTED_FORMAT_VERSIONS = ((1, 0), (2, 0))

  def __init__(self, debug=False, file_system_helper=None, output_writer=None):
    """Initializes a shared-cache strings (dsc) file.

    Args:
      debug (Optional[bool]): True if debug information should be written.
      file_system_helper (Optional[FileSystemHelper]): file system helper.
      output_writer (Optional[OutputWriter]): output writer.
    """
    super(DSCFile, self).__init__(
        debug=debug, file_system_helper=file_system_helper,
        output_writer=output_writer)
    self.ranges = []
    self.uuids = []

  def _ReadFileHeader(self, file_object):
    """Reads a file header.

    Args:
      file_object (file): file-like object.

    Returns:
      dsc_file_header: a file header.

    Raises:
      ParseError: if the file header cannot be read.
    """
    pass

  def _ReadImagePath(self, file_object, file_offset):
    """Reads an image path.

    Args:
      file_object (file): file-like object.
      file_offset (int): offset of the image path data relative to the start
          of the file.

    Returns:
      str: image path.

    Raises:
      ParseError: if the image path cannot be read.
    """
    pass

  def _ReadRangeDescriptors(
      self, file_object, file_offset, version, number_of_ranges):
    """Reads the range descriptors.

    Args:
      file_object (file): file-like object.
      file_offset (int): offset of the start of range descriptors data relative
          to the start of the file.
      version (int): major version of the file.
      number_of_ranges (int): the number of range descriptions to retrieve.

    Yields:
      DSCRange: a range.

    Raises:
      ParseError: if the file cannot be read.
    """
    pass

  def _ReadString(self, file_object, file_offset):
    """Reads a string.

    Args:
      file_object (file): file-like object.
      file_offset (int): offset of the string data relative to the start
          of the file.

    Returns:
      str: string.

    Raises:
      ParseError: if the string cannot be read.
    """
    pass

  def _ReadUUIDDescriptors(
      self, file_object, file_offset, version, number_of_uuids):
    """Reads the UUID descriptors.

    Args:
      file_object (file): file-like object.
      file_offset (int): offset of the start of UUID descriptors data relative
          to the start of the file.
      version (int): major version of the file
      number_of_uuids (int): the number of UUID descriptions to retrieve.

    Yields:
      DSCUUId: an UUID.

    Raises:
      ParseError: if the file cannot be read.
    """
    pass

  def GetImageValues(self, string_reference, is_dynamic):
    """Retrieves image values.

    Args:
      string_reference (int): reference of the string.
      is_dynamic (bool): dynamic flag.

    Returns:
      ImageValues: image value or None if not available.

    Raises:
      ParseError: if the image values cannot be read.
    """
    pass

  def ReadFileObject(self, file_object):
    """Reads a shared-cache strings (dsc) file-like object.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the file cannot be read.
    """
    pass


class TimesyncDatabaseFile(data_format.BinaryDataFile):
  """Timesync database file."""

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric and dtFormats definition files.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile('aul_timesync.yaml')

  _DEBUG_INFORMATION = data_format.BinaryDataFile.ReadDebugInformationFile(
      'aul_timesync.debug.yaml', custom_format_callbacks={
          'signature': '_FormatStreamAsString',
          'timestamp': '_FormatIntegerAsPosixTimeInNanoseconds'})

  _BOOT_RECORD_SIGNATURE = b'\xb0\xbb'
  _SYNC_RECORD_SIGNATURE = b'Ts'

  def __init__(self, debug=False, file_system_helper=None, output_writer=None):
    """Initializes a timesync database file.

    Args:
      debug (Optional[bool]): True if debug information should be written.
      file_system_helper (Optional[FileSystemHelper]): file system helper.
      output_writer (Optional[OutputWriter]): output writer.
    """
    super(TimesyncDatabaseFile, self).__init__(
        debug=debug, file_system_helper=file_system_helper,
        output_writer=output_writer)
    self._boot_record_data_type_map = self._GetDataTypeMap(
        'timesync_boot_record')
    self._sync_record_data_type_map = self._GetDataTypeMap(
        'timesync_sync_record')

  def _ReadRecord(self, file_object, file_offset):
    """Reads a boot or sync record.

    Args:
      file_object (file): file-like object.
      file_offset (int): offset of the start of the record relative to the start
          of the file.

    Returns:
      tuple[object, int]: boot or sync record and number of bytes read.

    Raises:
      ParseError: if the file cannot be read.
    """
    pass

  def ReadFileObject(self, file_object):
    """Reads a timesync file-like object.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the file cannot be read.
    """
    pass

  def ReadRecords(self):
    """Reads a timesync records.

    Yields:
      object: boot or sync record.

    Raises:
      ParseError: if the file cannot be read.
    """
    pass


class TraceV3File(data_format.BinaryDataFile):
  """Apple Unified Logging and Activity Tracing (tracev3) file."""

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric and dtFormats definition files.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile('aul_tracev3.yaml')

  _DEBUG_INFORMATION = data_format.BinaryDataFile.ReadDebugInformationFile(
      'aul_tracev3.debug.yaml', custom_format_callbacks={
          'array_of_catalog_sub_system_entries': (
              '_FormatArrayOfCatalogSubSystemEntries'),
          'array_of_catalog_uuid_entries': '_FormatArrayOfCatalogUUIDEntries',
          'array_of_chunk_tag': '_FormatChunkTag',
          'array_of_decimals': '_FormatArrayOfIntegersAsDecimals',
          'array_of_strings': '_FormatArrayOfStrings',
          'array_of_uuids': '_FormatArrayOfUUIDS',
          'chunk_tag': '_FormatChunkTag',
          'data_range': '_FormatDataRange',
          'header_flags': '_FormatHeaderFlags',
          'log_type': '_FormatFirehoseTracepointLogType',
          'posix_time': '_FormatIntegerAsPosixTime',
          'record_type': '_FormatFirehoseTracepointRecordType',
          'signature': '_FormatStreamAsString',
          'stream_type': '_FormatFirehoseStreamType',
          'tracepoint_flags': '_FormatFirehoseTracepointFlags'})

  _RECORD_TYPE_UNUSED = 0x00
  _RECORD_TYPE_ACTIVITY = 0x02
  _RECORD_TYPE_TRACE = 0x03
  _RECORD_TYPE_LOG = 0x04
  _RECORD_TYPE_SIGNPOST = 0x06
  _RECORD_TYPE_LOSS = 0x07

  _ACTIVITY_EVENT_TYPE_DESCRIPTIONS = {
      0x01: 'activityCreateEvent',
      0x03: 'userActionEvent'}

  _EVENT_TYPE_DESCRIPTIONS = {
      _RECORD_TYPE_LOG: 'logEvent',
      _RECORD_TYPE_LOSS: 'lossEvent',
      _RECORD_TYPE_SIGNPOST: 'signpostEvent',
      _RECORD_TYPE_TRACE: 'traceEvent'}

  _RECORD_TYPE_DESCRIPTIONS = {
      _RECORD_TYPE_ACTIVITY: 'Activity',
      _RECORD_TYPE_LOG: 'Log',
      _RECORD_TYPE_LOSS: 'Loss',
      _RECORD_TYPE_SIGNPOST: 'Signpost',
      _RECORD_TYPE_TRACE: 'Trace',
      _RECORD_TYPE_UNUSED: 'Unused'}

  _STREAM_TYPE_DESCRIPTIONS = {
      0x00: 'persist',
      0x01: 'special handling',
      0x02: 'memory',
      0x04: 'signpost'}

  _CHUNK_TAG_HEADER = 0x00001000
  _CHUNK_TAG_FIREHOSE = 0x00006001
  _CHUNK_TAG_OVERSIZE = 0x00006002
  _CHUNK_TAG_STATEDUMP = 0x00006003
  _CHUNK_TAG_SIMPLEDUMP = 0x00006004
  _CHUNK_TAG_CATALOG = 0x0000600b
  _CHUNK_TAG_CHUNK_SET = 0x0000600d

  _CHUNK_TAG_DESCRIPTIONS = {
      _CHUNK_TAG_HEADER: 'Header',
      _CHUNK_TAG_FIREHOSE: 'Firehose',
      _CHUNK_TAG_OVERSIZE: 'Oversize',
      _CHUNK_TAG_STATEDUMP: 'StateDump',
      _CHUNK_TAG_SIMPLEDUMP: 'SimpleDump',
      _CHUNK_TAG_CATALOG: 'Catalog',
      _CHUNK_TAG_CHUNK_SET: 'ChunkSet'}

  _DATA_ITEM_BINARY_DATA_VALUE_TYPES = (0x30, 0x32, 0xf2)
  _DATA_ITEM_NUMERIC_VALUE_TYPES = (0x00, 0x02)
  _DATA_ITEM_PRECISION_VALUE_TYPES = (0x10, 0x12)
  _DATA_ITEM_PRIVATE_STRING_VALUE_TYPES = (0x21, 0x41)
  _DATA_ITEM_PRIVATE_VALUE_TYPES = (
      0x01, 0x21, 0x25, 0x31, 0x35, 0x41, 0x45)
  _DATA_ITEM_STRING_VALUE_TYPES = (0x20, 0x22, 0x40, 0x42)

  _FLAG_HAS_ACTIVITY_IDENTIFIER = 0x0001
  _FLAG_HAS_LARGE_OFFSET = 0x0020
  _FLAG_HAS_PRIVATE_STRINGS_RANGE = 0x0100

  _SUPPORTED_STRINGS_FILE_TYPES = (0x0002, 0x0004, 0x0008, 0x000a, 0x000c)
  _UUIDTEXT_STRINGS_FILE_TYPES = (0x0002, 0x0008, 0x000a)

  _LOG_TYPE_DESCRIPTIONS = {
      0x00: 'Default',
      0x01: 'Info',
      0x02: 'Debug',
      0x03: 'Useraction',
      0x10: 'Error',
      0x11: 'Fault',
      0x40: 'Thread Signpost Event',
      0x41: 'Thread Signpost Start',
      0x42: 'Thread Signpost End',
      0x80: 'Process Signpost Event',
      0x81: 'Process Signpost Start',
      0x82: 'Process Signpost End',
      0xc0: 'System Signpost Event',
      0xc1: 'System Signpost Start',
      0xc2: 'System Signpost End'}

  _SIGNPOST_SCOPE_DESCRIPTIONS = {
      0x04: 'thread',
      0x08: 'process',
      0x0c: 'system'}

  _SIGNPOST_TYPE_DESCRIPTIONS = {
      0x00: 'event',
      0x01: 'begin',
      0x02: 'end'}

  _FORMAT_STRING_DECODERS = {
      'bool': BooleanFormatStringDecoder(
          false_value='false', true_value='true'),
      'BOOL': BooleanFormatStringDecoder(
          false_value='NO', true_value='YES'),
      'darwin.errno': ExtendedErrorCodeFormatStringDecoder(),
      'darwin.mode': FileModeFormatStringDecoder(),
      'errno': ExtendedErrorCodeFormatStringDecoder(),
      'in_addr': IPv4FormatStringDecoder(),
      'in6_addr': IPv6FormatStringDecoder(),
      'internal:f': FloatingPointFormatStringDecoder(),
      'internal:i': SignedIntegerFormatStringDecoder(),
      'internal:m': ErrorCodeFormatStringDecoder(),
      'internal:s': StringFormatStringDecoder(),
      'internal:u': UnsignedIntegerFormatStringDecoder(),
      'location:_CLClientManagerStateTrackerState': (
          LocationClientManagerStateFormatStringDecoder()),
      'location:_CLLocationManagerStateTrackerState': (
          LocationLocationManagerStateFormatStringDecoder()),
      'location:CLClientAuthorizationStatus': (
          LocationClientAuthorizationStatusFormatStringDecoder()),
      'location:escape_only': LocationEscapeOnlyFormatStringDecoder(),
      'location:SqliteResult': LocationSQLiteResultFormatStringDecoder(),
      'mdns:acceptable': BooleanFormatStringDecoder(
          false_value='unacceptable', true_value='acceptable'),
      'mdns:addrmv': BooleanFormatStringDecoder(
          false_value='rmv', true_value='add'),
      'mdns:dns.counts': MDNSDNSCountersFormatStringDecoder(),
      'mdns:dns.idflags': MDNSDNSIdentifierAndFlagsFormatStringDecoder(),
      'mdns:dnshdr': MDNSDNSHeaderFormatStringDecoder(),
      'mdns:protocol': MDNSProtocolFormatStringDecoder(),
      'mdns:nreason': MDNSReasonFormatStringDecoder(),
      'mdns:rrtype': MDNSResourceRecordTypeFormatStringDecoder(),
      'mdns:yesno': BooleanFormatStringDecoder(
          false_value='no', true_value='yes'),
      'network:in_addr': IPv4FormatStringDecoder(),
      'network:in6_addr': IPv6FormatStringDecoder(),
      'network:sockaddr': SocketAddressFormatStringDecoder(),
      'mask.hash': MaskHashFormatStringDecoder(),
      'odtypes:mbr_details': (
          OpenDirectoryMembershipDetailsFormatStringDecoder()),
      'odtypes:mbridtype': OpenDirectoryMembershipTypeFormatStringDecoder(),
      'odtypes:nt_sid_t': WindowsNTSecurityIdentifierFormatStringDecoder(),
      'odtypes:ODError': OpenDirectoryErrorFormatStringDecoder(),
      'signpost.description:attribute': (
          SignpostDescriptionAttributeFormatStringDecoder()),
      'signpost.description:begin_time': (
          SignpostDescriptionTimeFormatStringDecoder(time='begin')),
      'signpost.description:end_time': (
          SignpostDescriptionTimeFormatStringDecoder(time='end')),
      'signpost.telemetry:number1': (
          SignpostTelemetryNumberFormatStringDecoder(number=1)),
      'signpost.telemetry:number2': (
          SignpostTelemetryNumberFormatStringDecoder(number=2)),
      'signpost.telemetry:number3': (
          SignpostTelemetryNumberFormatStringDecoder(number=3)),
      'signpost.telemetry:string1': (
          SignpostTelemetryStringFormatStringDecoder(number=1)),
      'signpost.telemetry:string2': (
          SignpostTelemetryStringFormatStringDecoder(number=2)),
      'sockaddr': SocketAddressFormatStringDecoder(),
      'time_t': DateTimeInSecondsFormatStringDecoder(),
      'uuid_t': UUIDFormatStringDecoder()}

  _FORMAT_STRING_DECODER_NAMES = frozenset(_FORMAT_STRING_DECODERS.keys())

  _MAXIMUM_CACHED_FILES = 64
  _MAXIMUM_CACHED_IMAGE_VALUES = 8192

  _NANOSECONDS_PER_SECOND = 1000000000

  ACTIVITY_IDENTIFIER_BITMASK = (1 << 63) - 1

  def __init__(
      self, debug=False, error_on_warning=True, file_system_helper=None,
      output_writer=None):
    """Initializes a tracev3 file.

    Args:
      debug (Optional[bool]): True if debug information should be written.
      error_on_warning (Optional[bool]): True if warnings should be treated as
          errors.
      file_system_helper (Optional[FileSystemHelper]): file system helper.
      output_writer (Optional[OutputWriter]): output writer.
    """
    super(TraceV3File, self).__init__(
        debug=debug, file_system_helper=file_system_helper,
        output_writer=output_writer)
    self._boot_identifier = None
    self._cached_dsc_files = collections.OrderedDict()
    self._cached_image_values = collections.OrderedDict()
    self._cached_uuidtext_files = collections.OrderedDict()
    self._catalog = None
    self._catalog_process_information_entries = {}
    self._catalog_strings_map = {}
    self._chunk_index = 0
    self._error_on_warning = error_on_warning
    self._header_timebase = 1.0
    self._header_timestamp = 0
    self._sorted_timesync_sync_records = []
    self._timesync_boot_record = None
    self._timesync_path = None
    self._timesync_sync_records = []
    self._timesync_timebase = 1.0
    self._uuidtext_path = None

  def _BuildCatalogProcessInformationEntries(self, catalog):
    """Builds the catalog process information lookup table.

    Args:
      catalog (tracev3_catalog): catalog.

    Raises:
      ParseError: if a process information entry already exists.
    """
    pass

  def _CalculateFormatStringReference(
      self, tracepoint_data_object, string_reference):
    """Calculates the format string reference.

    Args:
      tracepoint_data_object (object): firehose tracepoint data object.
      string_reference (int): string reference.

    Returns:
      tuple[int, bool]: string reference and dynamic flag.
    """
    pass

  def _CalculateNameStringReference(self, tracepoint_data_object):
    """Calculates the name string reference.

    Args:
      tracepoint_data_object (object): firehose tracepoint data object.

    Returns:
      tuple[int, bool]: string reference and dynamic flag.
    """
    pass

  def _CalculateProgramCounter(self, tracepoint_data_object, image_text_offset):
    """Calculates the program counter.

    Args:
      tracepoint_data_object (object): firehose tracepoint data object.
      image_text_offset (int): image text offset.

    Returns:
      int: program counter.
    """
    pass

  def _DecodeValue(
      self, string_formatter, value_index, value_data, precision=None):
    """Decodes value data using the string formatter.

    Args:
      string_formatter (StringFormatter): string formatter.
      value_index (int): index of the value in the string formatter.
      value_data (bytes): value data.
      precision (Optional[int]): value format string precision.

    Returns:
      str: decoded value.
    """
    pass

  def _FormatArrayOfStrings(self, array_of_strings):
    """Formats an array of strings.

    Args:
      array_of_strings (list[str]): array of strings.

    Returns:
      str: formatted array of strings.
    """
    pass

  def _FormatArrayOfCatalogSubSystemEntries(self, array):
    """Formats an array of catalog sub system entries.

    Args:
      array (list[tracev3_catalog_sub_system_entry]): array of catalog sub
          system entries.

    Returns:
      str: formatted array of catalog sub system entries.
    """
    pass

  def _FormatArrayOfCatalogUUIDEntries(self, array):
    """Formats an array of catalog UUID entries.

    Args:
      array (list[tracev3_catalog_uuid_entry]): array of catalog UUID entries.

    Returns:
      str: formatted array of catalog UUID entries.
    """
    pass

  def _FormatArrayOfUUIDS(self, array_of_uuids):
    """Formats an array of UUIDs.

    Args:
      array_of_uuids (list[uuid]): array of UUIDs.

    Returns:
      str: formatted array of UUIDs.
    """
    pass

  def _FormatChunkTag(self, integer):
    """Formats a chunk tag.

    Args:
      integer (int): integer.

    Returns:
      str: integer formatted as chunk tag.
    """
    pass

  def _FormatDataRange(self, data_range):
    """Formats a data range.

    Args:
      data_range (tracev3_firehose_tracepoint_data_range): data range.

    Returns:
      str: formatted data range.
    """
    pass

  def _FormatFirehoseStreamType(self, integer):
    """Formats a firehose stream type.

    Args:
      integer (int): integer.

    Returns:
      str: integer formatted as firehose stream type.
    """
    pass

  def _FormatFirehoseTracepointFlags(self, integer):
    """Formats firehost tracepoint flags.

    Args:
      integer (int): integer.

    Returns:
      tuple[str, bool]: integer formatted as firehost tracepoint flags and
          False to indicate there should be no new line after value description.
    """
    pass

  def _FormatFirehoseTracepointLogType(self, integer):
    """Formats a firehose tracepoint log type.

    Args:
      integer (int): integer.

    Returns:
      str: integer formatted as firehose tracepoint log type.
    """
    pass

  def _FormatFirehoseTracepointRecordType(self, integer):
    """Formats a firehose tracepoint record type.

    Args:
      integer (int): integer.

    Returns:
      str: integer formatted as firehose tracepoint record type.
    """
    pass

  def _FormatHeaderFlags(self, integer):
    """Formats header flags.

    Args:
      integer (int): integer.

    Returns:
      tuple[str, bool]: integer formatted as header flags and False to indicate
          there should be no new line after value description.
    """
    pass

  def _GetCatalogSubSystemStringMap(self, catalog):
    """Retrieves a map of the catalog sub system strings and offsets.

    Args:
      catalog (tracev3_catalog): catalog.

    Returns:
      dict[int, str]: catalog sub system string per offset.
    """
    pass

  def _GetDataItemsAndValuesData(
      self, proc_id, tracepoint_data_object, values_data, private_data,
      oversize_chunks):
    """Retrieves the data items and values data.

    Args:
      proc_id (str): firehose tracepoint proc_id value.
      tracepoint_data_object (object): firehose tracepoint data object.
      values_data (bytes): (public) values data.
      private_data (bytes): private data.
      oversize_chunks (dict[str, oversize_chunk]): Oversize chunks per data
          reference.

    Returns:
      tuple[list[tracev3_data_item], bytes, bytes]: data items and values
          data and private data.
    """
    pass

  def _GetDSCFile(self, uuid_string):
    """Retrieves a specific shared-cache strings (DSC) file.

    Args:
      uuid_string (str): string representation of the UUID.

    Returns:
      DSCFile: a shared-cache strings (DSC) file or None if not available.
    """
    pass

  def _GetImageValues(
      self, process_information_entry, firehose_tracepoint,
      tracepoint_data_object, string_reference, is_dynamic):
    """Retrieves image values.

    Args:
      process_information_entry (tracev3_catalog_process_information_entry):
          process information entry.
      firehose_tracepoint (tracev3_firehose_tracepoint): firehose tracepoint.
      tracepoint_data_object (object): firehose tracepoint data object.
      string_reference (int): string reference.
      is_dynamic (bool): dynamic flag.

    Returns:
      ImageValues: image values.

    Raises:
      ParseError: if the image values cannot be retrieved.
    """
    pass

  def _GetProcessImageValues(self, process_information_entry):
    """Retrieves the process image value.

    Args:
      process_information_entry (tracev3_catalog_process_information_entry):
          process information entry.

    Returns:
      tuple[uuid.UUID, str]: process image identifier and path or (None, None)
          if not available.
    """
    pass

  def _GetSubSystemStrings(
      self, process_information_entry, sub_system_identifier):
    """Retrieves the sub system strings.

    Args:
      process_information_entry (tracev3_catalog_process_information_entry):
          process information entry.
      sub_system_identifier (int): sub system identifier.

    Returns:
      tuple[str, str]: category and sub system or (None, None) if not available.
    """
    pass

  def _GetTimestamp(self, continuous_time, description='Continuous time'):
    """Determine the timestamp from a continuous time.

    Args:
      continuous_time (int): continuous time.
      description (Optional[str]): description of the time value.

    Returns:
      int: timestamp containing the number of nanoseconds since January 1, 1970
          00:00:00.000000000.
    """
    pass

  def _GetTraceIdentifier(self, firehose_tracepoint):
    """Determines a trace identifier.

    Args:
      firehose_tracepoint (tracev3_firehose_tracepoint): firehose tracepoint.

    Returns:
      int: trace identifier.
    """
    pass

  def _GetTimesyncRecord(self, continuous_time):
    """Retrieves a timesync record corresponding to the continuous time.

    Args:
      continuous_time (int): continuous time.

    Returns:
      timesync_sync_record: timesync sync record or None if not available.
    """
    pass

  def _GetUUIDTextFile(self, uuid_string):
    """Retrieves a specific uuidtext file.

    Args:
      uuid_string (str): string representation of the UUID.

    Returns:
      UUIDTextFile: an uuidtext file or None if not available.
    """
    pass

  def _OpenDSCFile(self, uuid_string):
    """Opens a specific shared-cache strings (DSC) file.

    Args:
      uuid_string (str): string representation of the UUID.

    Returns:
      DSCFile: a shared-cache strings (DSC) file or None if not available.
    """
    pass

  def _OpenTimesyncDatabaseFile(self, filename):
    """Opens a specific timesync database file.

    Args:
      filename (str): name of the timesync database file.

    Returns:
      TimesyncDatabaseFile: a timesync database file or None if not available.
    """
    pass

  def _OpenUUIDTextFile(self, uuid_string):
    """Opens a specific uuidtext file.

    Args:
      uuid_string (str): string representation of the UUID.

    Returns:
      UUIDTextFile: an uuidtext file or None if not available.
    """
    pass

  def _RaiseParserWarning(self, message):
    """Raises a non-fatal parser warning.

    Args:
      message (str): warning message.

    Raises:
      ParseError: if warning are treated as errors.
    """
    pass

  def _ReadCatalog(self, file_object, file_offset, chunk_data_size):
    """Reads a catalog.

    Args:
      file_object (file): file-like object.
      file_offset (int): offset of the catalog data relative to the start
          of the file.
      chunk_data_size (int): size of the catalog chunk data.

    Returns:
      tracev3_catalog: catalog.

    Raises:
      ParseError: if the chunk header cannot be read.
    """
    pass

  def _ReadChunkHeader(self, file_object, file_offset):
    """Reads a chunk header.

    Args:
      file_object (file): file-like object.
      file_offset (int): offset of the chunk header relative to the start
          of the file.

    Returns:
      tracev3_chunk_header: a chunk header.

    Raises:
      ParseError: if the chunk header cannot be read.
    """
    pass

  def _ReadChunkSet(
        self, file_object, file_offset, chunk_header, oversize_chunks):
    """Reads a chunk set.

    Args:
      file_object (file): file-like object.
      file_offset (int): offset of the chunk set data relative to the start
          of the file.
      chunk_header (tracev3_chunk_header): the chunk header of the chunk set.
      oversize_chunks (dict[str, oversize_chunk]): Oversize chunks per data
          reference.

    Yields:
      LogEntry: a log entry.

    Raises:
      ParseError: if the chunk header cannot be read.
    """
    pass

  def _ReadBacktraceData(self, flags, backtrace_data, data_offset):
    """Reads firehose tracepoint backtrace data.

    Args:
      flags (int): firehose tracepoint flags.
      backtrace_data (bytes): firehose tracepoint backtrace data.
      data_offset (int): offset of the firehose tracepoint backtrace data
          relative to the start of the chunk set.

    Returns:
      list[BacktraceFrame]: backtrace frames.

    Raises:
      ParseError: if the backtrace data cannot be read.
    """
    pass

  def _ReadDataItems(
      self, data_items, values_data, private_data, private_data_range_offset,
      string_formatter):
    """Reads data items.

    Args:
      data_items (list[tracev3_data_item]): data items.
      values_data (bytes): (public) values data.
      private_data (bytes): firehose private data.
      private_data_range_offset (int): offset of the private data range
          relative to the start of the private data.
      string_formatter (StringFormatter): string formatter.

    Returns:
      list[str]: values formatted as strings.

    Raises:
      ParseError: if the data items cannot be read.
    """
    pass

  def _ReadFirehoseChunkData(
      self, chunk_data, chunk_data_size, data_offset, oversize_chunks):
    """Reads firehose chunk data.

    Args:
      chunk_data (bytes): firehose chunk data.
      chunk_data_size (int): size of the firehose chunk data.
      data_offset (int): offset of the firehose chunk relative to the start
          of the chunk set.
      oversize_chunks (dict[str, oversize_chunk]): Oversize chunks per data
          reference.

    Yields:
      LogEntry: a log entry.

    Raises:
      ParseError: if the firehose chunk cannot be read.
    """
    pass

  def _ReadFirehoseTracepointData(self, tracepoint_data, data_offset):
    """Reads firehose tracepoint data.

    Args:
      tracepoint_data (bytes): firehose tracepoint data.
      data_offset (int): offset of the firehose tracepoint relative to
          the start of the chunk set.

    Returns:
      tuple[tracev3_firehose_tracepoint, int]: firehose tracepoint and number
          of bytes read.

    Raises:
      ParseError: if the firehose tracepoint cannot be read.
    """
    pass

  def _ReadFirehoseTracepointActivityData(
      self, log_type, flags, tracepoint_data, data_offset):
    """Reads firehose tracepoint activity data.

    Args:
      log_type (int): firehose tracepoint log type.
      flags (int): firehose tracepoint flags.
      tracepoint_data (bytes): firehose tracepoint data.
      data_offset (int): offset of the firehose tracepoint data relative to
          the start of the chunk set.

    Returns:
      tuple[tracev3_firehose_tracepoint_activity, int]: activity and the number
          of bytes read.

    Raises:
      ParseError: if the activity data cannot be read.
    """
    pass

  def _ReadFirehoseTracepointLogData(self, flags, tracepoint_data, data_offset):
    """Reads firehose tracepoint log data.

    Args:
      flags (int): firehose tracepoint flags.
      tracepoint_data (bytes): firehose tracepoint data.
      data_offset (int): offset of the firehose tracepoint data relative to
          the start of the chunk set.

    Returns:
      tuple[tracev3_firehose_tracepoint_log, int]: log and the number of bytes
          read.

    Raises:
      ParseError: if the log data cannot be read.
    """
    pass

  def _ReadFirehoseTracepointLossData(
      self, flags, tracepoint_data, data_offset):
    """Reads firehose tracepoint loss data.

    Args:
      flags (int): firehose tracepoint flags.
      tracepoint_data (bytes): firehose tracepoint data.
      data_offset (int): offset of the firehose tracepoint data relative to
          the start of the chunk set.

    Returns:
      tuple[tracev3_firehose_tracepoint_loss, int]: loss and the number of bytes
          read.

    Raises:
      ParseError: if the loss data cannot be read.
    """
    pass

  def _ReadFirehoseTracepointSignpostData(
      self, flags, tracepoint_data, data_offset):
    """Reads firehose tracepoint signpost data.

    Args:
      flags (int): firehose tracepoint flags.
      tracepoint_data (bytes): firehose tracepoint data.
      data_offset (int): offset of the firehose tracepoint data relative to
          the start of the chunk set.

    Returns:
      tuple[tracev3_firehose_tracepoint_signpost, int]: signpost and the number
          of bytes read.

    Raises:
      ParseError: if the signpost data cannot be read.
    """
    pass

  def _ReadFirehoseTracepointTraceData(
      self, flags, tracepoint_data, data_offset):
    """Reads firehose tracepoint trace data.

    Args:
      flags (int): firehose tracepoint flags.
      tracepoint_data (bytes): firehose tracepoint data.
      data_offset (int): offset of the firehose tracepoint data relative to
          the start of the chunk set.

    Returns:
      tuple[tracev3_firehose_tracepoint_trace, int]: trace and the number of
          bytes read.

    Raises:
      ParseError: if the trace data cannot be read.
    """
    pass

  def _ReadFirehoseTracepointTraceValuesData(
      self, trace, values_data, string_formatter):
    """Reads firehose tracepoint trace values data.

    Args:
      trace (tracev3_firehose_tracepoint_trace): trace.
      values_data (bytes): (public) values data.
      string_formatter (StringFormatter): string formatter.

    Returns:
      list[str]: values formatted as strings.

    Raises:
      ParseError: if the values cannot be read.
    """
    pass

  def _ReadHeaderChunk(self, file_object, file_offset):
    """Reads a header chunk.

    Args:
       file_object (file): file-like object.
       file_offset (int): offset of the chunk relative to the start of the file.

    Returns:
      header_chunk: a header chunk.

    Raises:
      ParseError: if the header chunk cannot be read.
    """
    pass

  def _ReadOversizeChunkData(self, chunk_data, chunk_data_size, data_offset):
    """Reads Oversize chunk data.

    Args:
      chunk_data (bytes): Oversize chunk data.
      chunk_data_size (int): size of the Oversize chunk data.
      data_offset (int): offset of the Oversize chunk relative to the start
          of the chunk set.

    Returns:
      oversize_chunk: an Oversize chunk.

    Raises:
      ParseError: if the chunk cannot be read.
    """
    pass

  def _ReadSimpleDumpChunkData(self, chunk_data, chunk_data_size, data_offset):
    """Reads SimpleDump chunk data.

    Args:
      chunk_data (bytes): SimpleDump chunk data.
      chunk_data_size (int): size of the SimpleDump chunk data.
      data_offset (int): offset of the SimpleDump chunk relative to the start
          of the chunk set.

    Yields:
      LogEntry: a log entry.

    Raises:
      ParseError: if the chunk cannot be read.
    """
    pass

  def _ReadStateDumpChunkData(self, chunk_data, chunk_data_size, data_offset):
    """Reads StateDump chunk data.

    Args:
      chunk_data (bytes): StateDump chunk data.
      chunk_data_size (int): size of the StateDump chunk data.
      data_offset (int): offset of the StateDump chunk relative to the start
          of the chunk set.

    Yields:
      LogEntry: a log entry.

    Raises:
      ParseError: if the chunk cannot be read.
    """
    pass

  def _ReadTimesyncRecords(self, boot_identifier):
    """Reads the timesync records corresponding to the boot identifier.

    Args:
      boot_identifier (str): boot identifier (UUID).
    """
    pass

  def Close(self):
    """Closes a tracev3 file.

    Raises:
      IOError: if the file is not opened.
      OSError: if the file is not opened.
    """
    pass

  def ReadFileObject(self, file_object):
    """Reads a tracev3 file-like object.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the file cannot be read.
    """
    pass

  def ReadLogEntries(self):
    """Reads log traces.

    Yields:
      LogEntry: a log entry.

    Raises:
      ParseError: if the file cannot be read.
    """
    pass


class UUIDTextFile(data_format.BinaryDataFile):
  """Apple Unified Logging and Activity Tracing (uuidtext) file."""

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric and dtFormats definition files.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile('aul_uuidtext.yaml')

  _DEBUG_INFORMATION = data_format.BinaryDataFile.ReadDebugInformationFile(
      'aul_uuidtext.debug.yaml', custom_format_callbacks={
          'array_of_entry_descriptors': '_FormatArrayOfEntryDescriptors',
          'signature': '_FormatStreamAsString'})

  def __init__(self, debug=False, file_system_helper=None, output_writer=None):
    """Initializes an uuidtext file.

    Args:
      debug (Optional[bool]): True if debug information should be written.
      file_system_helper (Optional[FileSystemHelper]): file system helper.
      output_writer (Optional[OutputWriter]): output writer.
    """
    super(UUIDTextFile, self).__init__(
        debug=debug, file_system_helper=file_system_helper,
        output_writer=output_writer)
    self._entry_descriptors = []
    self._file_footer = None

  def _FormatArrayOfEntryDescriptors(self, array_of_entry_descriptors):
    """Formats an array of entry descriptors.

    Args:
      array_of_entry_descriptors (list[uuidtext_entry_descriptor]): array of
          entry descriptors.

    Returns:
      str: formatted array of entry descriptors.
    """
    pass

  def _ReadFileFooter(self, file_object, file_offset):
    """Reads a file footer.

    Args:
      file_object (file): file-like object.
      file_offset (int): offset of the file footer relative to the start
          of the file.

    Returns:
      uuidtext_file_footer: a file footer.

    Raises:
      ParseError: if the file footer cannot be read.
    """
    pass

  def _ReadFileHeader(self, file_object):
    """Reads a file header.

    Args:
      file_object (file): file-like object.

    Returns:
      uuidtext_file_header: a file header.

    Raises:
      ParseError: if the file header cannot be read.
    """
    pass

  def _ReadString(self, file_object, file_offset):
    """Reads a string.

    Args:
      file_object (file): file-like object.
      file_offset (int): offset of the string data relative to the start
          of the file.

    Returns:
      str: string.

    Raises:
      ParseError: if the string cannot be read.
    """
    pass

  def GetString(self, string_reference):
    """Retrieves a string.

    Args:
      string_reference (int): reference of the string.

    Returns:
      str: string or None if not available.

    Raises:
      ParseError: if the string cannot be read.
    """
    pass

  def GetImagePath(self):
    """Retrieves the image path.

    Returns:
      str: image path or None if not available.
    """
    pass

  def ReadFileObject(self, file_object):
    """Reads an uuidtext file-like object.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the file cannot be read.
    """
    pass
