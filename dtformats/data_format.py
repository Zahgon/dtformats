# -*- coding: utf-8 -*-
"""Binary data format."""

import abc
import os

from dfdatetime import filetime as dfdatetime_filetime
from dfdatetime import hfs_time as dfdatetime_hfs_time
from dfdatetime import posix_time as dfdatetime_posix_time

from dtfabric import errors as dtfabric_errors
from dtfabric.runtime import data_maps as dtfabric_data_maps
from dtfabric.runtime import fabric as dtfabric_fabric

from dtformats import errors
from dtformats import file_system
from dtformats import yaml_definitions_file


class BinaryDataFormat(object):
  """Binary data format."""

  _DEBUG_FORMAT_CALLBACKS = {
      'binary_data': '_FormatDataInHexadecimal',
      'decimal': '_FormatIntegerAsDecimal',
      'floating_point': '_FormatFloatingPoint',
      'hexadecimal_2digits': '_FormatIntegerAsHexadecimal2',
      'hexadecimal_4digits': '_FormatIntegerAsHexadecimal4',
      'hexadecimal_8digits': '_FormatIntegerAsHexadecimal8',
      'string': '_FormatString',
      'uuid': '_FormatUUIDAsString'}

  # The dtFormats debug information, which must be set by a subclass using the
  # ReadDebugInformationFile class method.
  _DEBUG_INFORMATION = None

  # Preserve the absolute path value of __file__ in case it is changed at
  # run-time.
  _DEFINITION_FILES_PATH = os.path.dirname(__file__)

  # The dtFabric fabric, which must be set by a subclass using the
  # ReadDefinitionFile class method.
  _FABRIC = None

  _HEXDUMP_CHARACTER_MAP = [
      '.' if byte < 0x20 or byte > 0x7e else chr(byte) for byte in range(256)]

  # Byte values that are considered non-printable characters.
  _NON_PRINTABLE_BYTE_VALUES = {
      value: f'\\x{value:02x}' for value in range(0, 0x20)}
  _NON_PRINTABLE_BYTE_VALUES.update({
      value: f'\\x{value:02x}' for value in range(0x7f, 0xff)})
  _NON_PRINTABLE_BYTE_VALUES_TRANSLATION_TABLE = str.maketrans(
      _NON_PRINTABLE_BYTE_VALUES)

  def __init__(self, debug=False, output_writer=None):
    """Initializes a binary data format.

    Args:
      debug (Optional[bool]): True if debug information should be written.
      output_writer (Optional[OutputWriter]): output writer.
    """
    super(BinaryDataFormat, self).__init__()
    self._data_type_maps = {}
    self._debug = debug
    self._output_writer = output_writer

  def _DebugPrintData(self, description, data):
    """Prints data for debugging.

    Args:
      description (str): description.
      data (bytes): data.
    """
    pass

  def _DebugPrintDecimalValue(self, description, value):
    """Prints a decimal value for debugging.

    Args:
      description (str): description.
      value (int): value.
    """
    pass

  def _DebugPrintFiletimeValue(self, description, value):
    """Prints a FILETIME timestamp value for debugging.

    Args:
      description (str): description.
      value (object): value.
    """
    pass

  def _DebugPrintStructureObject(self, structure_object, debug_info):
    """Prints structure object debug information.

    Args:
      structure_object (object): structure object.
      debug_info (list[tuple[str, str, int]]): debug information.
    """
    pass

  def _DebugPrintPosixTimeValue(self, description, value):
    """Prints a POSIX timestamp value for debugging.

    Args:
      description (str): description.
      value (object): value.
    """
    pass

  def _DebugPrintText(self, text):
    """Prints text for debugging.

    Args:
      text (str): text.
    """
    pass

  def _DebugPrintValue(self, description, value):
    """Prints a value for debugging.

    Args:
      description (str): description.
      value (object): value.
    """
    pass

  def _FormatDataInHexadecimal(self, data):
    """Formats data in a hexadecimal representation.

    Args:
      data (bytes): data.

    Returns:
      tuple[str, bool]: hexadecimal representation of the data and True to
          indicate there should be a new line after value description.
    """
    pass

  def _FormatArrayOfIntegersAsDecimals(self, array_of_integers):
    """Formats an array of integers as decimals.

    Args:
      array_of_integers (list[int]): array of integers.

    Returns:
      tuple[str, bool]: array of integers formatted as decimals and False to
          indicate there should be no new line after value description.
    """
    pass

  def _FormatArrayOfIntegersAsOffsets(self, array_of_integers):
    """Formats an array of integers as offset.

    Args:
      array_of_integers (list[int]): array of integers.

    Returns:
      tuple[str, bool]: array of integers formatted as offsets and False to
          indicate there should be no new line after value description.
    """
    pass

  def _FormatArrayOfIntegersAsIPv4Address(self, array_of_integers):
    """Formats an array of integers as an IPv4 address.

    Args:
      array_of_integers (list[int]): array of integers.

    Returns:
      tuple[str, bool]: array of integers formatted as an IPv4 address or None
          if the number of integers in the array is not supported and False to
          indicate there should be no new line after value description.
    """
    pass

  def _FormatArrayOfIntegersAsIPv6Address(self, array_of_integers):
    """Formats an array of integers as an IPv6 address.

    Args:
      array_of_integers (list[int]): array of integers.

    Returns:
      tuple[str, bool]: array of integers formatted as an IPv6 address or None
          if the number of integers in the array is not supported and False to
          indicate there should be no new line after value description.
    """
    pass

  def _FormatFloatingPoint(self, floating_point):
    """Formats a floating-point number.

    Args:
      floating_point (float): floating-point number.

    Returns:
      tuple[str, bool]: formatted floating-point number and False to indicate
          there should be no new line after value description.
    """
    pass

  def _FormatIntegerAsDecimal(self, integer):
    """Formats an integer as a decimal.

    Args:
      integer (int): integer.

    Returns:
      tuple[str, bool]: integer formatted as a decimal and False to indicate
          there should be no new line after value description.
    """
    pass

  def _FormatIntegerAsFiletime(self, integer):
    """Formats an integer as a FILETIME date and time value.

    Args:
      integer (int): integer.

    Returns:
      tuple[str, bool]: integer formatted as a FILETIME date and time value and
          False to indicate there should be no new line after value description.
    """
    pass

  def _FormatIntegerAsHexadecimal2(self, integer):
    """Formats an integer as an 2-digit hexadecimal.

    Args:
      integer (int): integer.

    Returns:
      tuple[str, bool]: integer formatted as a 2-digit hexadecimal and False
          to indicate there should be no new line after value description.
    """
    pass

  def _FormatIntegerAsHexadecimal4(self, integer):
    """Formats an integer as an 4-digit hexadecimal.

    Args:
      integer (int): integer.

    Returns:
      tuple[str, bool]: integer formatted as a 4-digit hexadecimal and False
          to indicate there should be no new line after value description.
    """
    pass

  def _FormatIntegerAsHexadecimal8(self, integer):
    """Formats an integer as an 8-digit hexadecimal.

    Args:
      integer (int): integer.

    Returns:
      tuple[str, bool]: integer formatted as a 8-digit hexadecimal and False
          to indicate there should be no new line after value description.
    """
    pass

  def _FormatIntegerAsHFSTime(self, integer):
    """Formats an integer as a HFS date and time value.

    Args:
      integer (int): integer.

    Returns:
      str: integer formatted as a HFS date and time value.
    """
    pass

  def _FormatIntegerAsPosixTime(self, integer):
    """Formats an integer as a POSIX date and time value.

    Args:
      integer (int): integer.

    Returns:
      str: integer formatted as a POSIX date and time value.
    """
    pass

  def _FormatIntegerAsPosixTimeInMicroseconds(self, integer):
    """Formats an integer as a POSIX date and time in microseconds value.

    Args:
      integer (int): integer.

    Returns:
      str: integer formatted as a POSIX date and time in microseconds value.
    """
    pass

  def _FormatIntegerAsPosixTimeInNanoseconds(self, integer):
    """Formats an integer as a POSIX date and time in nanoseconds value.

    Args:
      integer (int): integer.

    Returns:
      str: integer formatted as a POSIX date and time in nanoseconds value.
    """
    pass

  def _FormatIntegerAsOffset(self, integer):
    """Formats an integer as an offset.

    Args:
      integer (int): integer.

    Returns:
      str: integer formatted as an offset.
    """
    pass

  def _FormatStreamAsString(self, stream):
    """Formats a stream.

    Args:
      stream (bytes): stream.

    Returns:
      str: formatted stream.
    """
    pass

  def _FormatString(self, string):
    """Formats a string.

    Args:
      string (str): string.

    Returns:
      str: formatted string.
    """
    pass

  def _FormatStructureObject(self, structure_object, debug_info):
    """Formats a structure object debug information.

    Args:
      structure_object (object): structure object.
      debug_info (list[tuple[str, str, int]]): debug information.

    Returns:
      str: structure object debug information.
    """
    pass

  def _FormatUUIDAsString(self, uuid):
    """Formats an UUID as string.

    Args:
      uuid (uuid.UUID): UUID.

    Returns:
      str: UUID formatted as string.
    """
    pass

  def _FormatValue(self, description, value):
    """Formats a value for debugging.

    Args:
      description (str): description.
      value (object): value.

    Returns:
      str: formatted value.
    """
    pass

  def _GetDataTypeMap(self, name):
    """Retrieves a data type map defined by the definition file.

    The data type maps are cached for reuse.

    Args:
      name (str): name of the data type as defined by the definition file.

    Returns:
      dtfabric.DataTypeMap: data type map which contains a data type definition,
          such as a structure, that can be mapped onto binary data.

    Raises:
      RuntimeError: if '_FABRIC' is not set.
    """
    pass

  def _ReadData(self, file_object, file_offset, data_size, description):
    """Reads data.

    Args:
      file_object (file): a file-like object.
      file_offset (int): offset of the data relative to the start of
          the file-like object.
      data_size (int): size of the data.
      description (str): description of the data.

    Returns:
      bytes: byte stream containing the data.

    Raises:
      ParseError: if the data cannot be read.
      ValueError: if the file-like object is missing.
    """
    pass

  def _ReadStructureFromByteStream(
      self, byte_stream, file_offset, data_type_map, description, context=None):
    """Reads a structure from a byte stream.

    Args:
      byte_stream (bytes): byte stream.
      file_offset (int): offset of the structure data relative to the start
          of the file-like object.
      data_type_map (dtfabric.DataTypeMap): data type map of the structure.
      description (str): description of the structure.
      context (Optional[dtfabric.DataTypeMapContext]): data type map context.

    Returns:
      object: structure values object.

    Raises:
      ParseError: if the structure cannot be read.
      ValueError: if file-like object or data type map is missing.
    """
    pass

  def _ReadStructureFromFileObject(
      self, file_object, file_offset, data_type_map, description):
    """Reads a structure from a file-like object.

    If the data type map has a fixed size this method will read the predefined
    number of bytes from the file-like object. If the data type map has a
    variable size, depending on values in the byte stream, this method will
    continue to read from the file-like object until the data type map can be
    successfully mapped onto the byte stream or until an error occurs.

    Args:
      file_object (file): a file-like object to parse.
      file_offset (int): offset of the structure data relative to the start
          of the file-like object.
      data_type_map (dtfabric.DataTypeMap): data type map of the structure.
      description (str): description of the structure.

    Returns:
      tuple[object, int]: structure values object and data size of
          the structure.

    Raises:
      ParseError: if the structure cannot be read.
      ValueError: if the file-like object is missing.
    """
    pass

  def _ReadStructureObjectFromFileObject(
      self, file_object, file_offset, data_type_map_name, description,
      debug_info=None):
    """Reads a structure object from a file-like object.

    Args:
      file_object (file): file-like object.
      file_offset (int): offset of the structure data relative to the start
          of the file-like object.
      data_type_map_name (str): name of the data type map of the structure.
      description (str): description of the structure.
      debug_info (Optional[list[tuple[str, str, int]]]): debug information.

    Returns:
      object: structure object.

    Raises:
      ParseError: if the structure cannot be read.
      RuntimeError: if '_FABRIC' is not set.
      ValueError: if the file-like object is missing.
    """
    pass

  @classmethod
  def ReadDebugInformationFile(cls, filename, custom_format_callbacks=None):
    """Reads a dtFormats debug definition file.

    Args:
      filename (str): name of the dtFormats debug definition file.
      custom_format_callbacks (dict[str, str]): custom format callbacks.

    Returns:
      dict[str, list[tuple[str, str, str]]]: debug information per data type
          map.
    """
    if not filename:
      return {}

    debug_information_per_data_type_map = {}

    debug_definitions_file = yaml_definitions_file.YAMLDebugDefinitionsFile()

    custom_format_callbacks = custom_format_callbacks or {}

    path = os.path.join(cls._DEFINITION_FILES_PATH, filename)
    for debug_definition in debug_definitions_file.ReadFromFile(path):
      debug_information = []
      for attribute in debug_definition.attributes.values():
        if attribute.format.startswith('custom:'):
          callback = custom_format_callbacks.get(attribute.format[7:], None)
        else:
          callback = cls._DEBUG_FORMAT_CALLBACKS.get(attribute.format, None)

        debug_information_tuple = (
            attribute.name, attribute.description, callback)
        debug_information.append(debug_information_tuple)

      debug_information_per_data_type_map[debug_definition.data_type_map] = (
          debug_information)

    return debug_information_per_data_type_map

  @classmethod
  def ReadDefinitionFile(cls, filename):
    """Reads a dtFabric definition file.

    Args:
      filename (str): name of the dtFabric definition file.

    Returns:
      dtfabric.DataTypeFabric: data type fabric which contains the data format
          data type maps of the data type definition, such as a structure, that
          can be mapped onto binary data or None if no filename is provided.
    """
    if not filename:
      return None

    path = os.path.join(cls._DEFINITION_FILES_PATH, filename)
    with open(path, 'rb') as file_object:
      definition = file_object.read()

    return dtfabric_fabric.DataTypeFabric(yaml_definition=definition)


class BinaryDataFile(BinaryDataFormat):
  """Binary data file."""

  def __init__(self, debug=False, file_system_helper=None, output_writer=None):
    """Initializes a binary data file.

    Args:
      debug (Optional[bool]): True if debug information should be written.
      file_system_helper (Optional[FileSystemHelper]): file system helper.
      output_writer (Optional[OutputWriter]): output writer.
    """
    if not file_system_helper:
      file_system_helper = file_system.NativeFileSystemHelper()

    super(BinaryDataFile, self).__init__(
        debug=debug, output_writer=output_writer)
    self._file_object = None
    self._file_object_opened_in_object = False
    self._file_size = 0
    self._file_system_helper = file_system_helper
    self._path = None

  def Close(self):
    """Closes a binary data file.

    Raises:
      IOError: if the file is not opened.
      OSError: if the file is not opened.
    """
    pass

  def Open(self, path):
    """Opens a binary data file.

    Args:
      path (str): path to the file.

    Raises:
      IOError: if the file is already opened.
      OSError: if the file is already opened.
    """
    pass

  @abc.abstractmethod
  def ReadFileObject(self, file_object):
    """Reads binary data from a file-like object.

    Args:
      file_object (file): file-like object.
    """
