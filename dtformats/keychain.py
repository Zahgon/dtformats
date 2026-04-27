# -*- coding: utf-8 -*-
"""MacOS keychain database files."""

import collections

from dtfabric.runtime import data_maps as dtfabric_data_maps

from dtformats import data_format
from dtformats import errors


class KeychainDatabaseColumn(object):
  """MacOS keychain database column.

  Attributes:
    attribute_data_type (int): attribute (data) type.
    attribute_identifier (int): attribute identifier.
    attribute_name (str): attribute name.
  """

  def __init__(self):
    """Initializes a MacOS keychain database column."""
    super(KeychainDatabaseColumn, self).__init__()
    self.attribute_data_type = None
    self.attribute_identifier = None
    self.attribute_name = None


class KeychainDatabaseTable(object):
  """MacOS keychain database table.

  Attributes:
    columns (list[KeychainDatabaseColumn]): columns.
    records (list[dict[str, object]]): records.
    relation_identifier (int): relation identifier.
    relation_name (str): relation name.
  """

  def __init__(self):
    """Initializes a MacOS keychain database table."""
    super(KeychainDatabaseTable, self).__init__()
    self.columns = []
    self.records = []
    self.relation_identifier = None
    self.relation_name = None


class KeychainDatabaseFile(data_format.BinaryDataFile):
  """MacOS keychain database file."""

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric and dtFormats definition files.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile('keychain.yaml')

  _DEBUG_INFORMATION = data_format.BinaryDataFile.ReadDebugInformationFile(
      'keychain.debug.yaml', custom_format_callbacks={
          'record_offsets': '_FormatRecordOffsets',
          'record_type': '_FormatIntegerAsRecordType',
          'signature': '_FormatStreamAsString',
          'table_offsets': '_FormatTableOffsets'})

  _RECORD_TYPE_CSSM_DL_DB_SCHEMA_INFO = 0x00000000
  _RECORD_TYPE_CSSM_DL_DB_SCHEMA_INDEXES = 0x00000001
  _RECORD_TYPE_CSSM_DL_DB_SCHEMA_ATTRIBUTES = 0x00000002

  _TABLE_NAMES = {
      0x00000000: 'CSSM_DL_DB_SCHEMA_INFO',
      0x00000001: 'CSSM_DL_DB_SCHEMA_INDEXES',
      0x00000002: 'CSSM_DL_DB_SCHEMA_ATTRIBUTES',
      0x00000003: 'CSSM_DL_DB_SCHEMA_PARSING_MODULE',
      0x0000000a: 'CSSM_DL_DB_RECORD_ANY',
      0x0000000b: 'CSSM_DL_DB_RECORD_CERT',
      0x0000000c: 'CSSM_DL_DB_RECORD_CRL',
      0x0000000d: 'CSSM_DL_DB_RECORD_POLICY',
      0x0000000e: 'CSSM_DL_DB_RECORD_GENERIC',
      0x0000000f: 'CSSM_DL_DB_RECORD_PUBLIC_KEY',
      0x00000010: 'CSSM_DL_DB_RECORD_PRIVATE_KEY',
      0x00000011: 'CSSM_DL_DB_RECORD_SYMMETRIC_KEY',
      0x00000012: 'CSSM_DL_DB_RECORD_ALL_KEYS',
      0x80000000: 'CSSM_DL_DB_RECORD_GENERIC_PASSWORD',
      0x80000001: 'CSSM_DL_DB_RECORD_INTERNET_PASSWORD',
      0x80000002: 'CSSM_DL_DB_RECORD_APPLESHARE_PASSWORD',
      0x80000003: 'CSSM_DL_DB_RECORD_USER_TRUST',
      0x80000004: 'CSSM_DL_DB_RECORD_X509_CRL',
      0x80000005: 'CSSM_DL_DB_RECORD_UNLOCK_REFERRAL',
      0x80000006: 'CSSM_DL_DB_RECORD_EXTENDED_ATTRIBUTE',
      0x80001000: 'CSSM_DL_DB_RECORD_X509_CERTIFICATE',
      0x80008000: 'CSSM_DL_DB_RECORD_METADATA'}

  _ATTRIBUTE_DATA_TYPES = {
      0: 'CSSM_DB_ATTRIBUTE_FORMAT_STRING',
      1: 'CSSM_DB_ATTRIBUTE_FORMAT_SINT32',
      2: 'CSSM_DB_ATTRIBUTE_FORMAT_UINT32',
      3: 'CSSM_DB_ATTRIBUTE_FORMAT_BIG_NUM',
      4: 'CSSM_DB_ATTRIBUTE_FORMAT_REAL',
      5: 'CSSM_DB_ATTRIBUTE_FORMAT_TIME_DATE',
      6: 'CSSM_DB_ATTRIBUTE_FORMAT_BLOB',
      7: 'CSSM_DB_ATTRIBUTE_FORMAT_MULTI_UINT32',
      8: 'CSSM_DB_ATTRIBUTE_FORMAT_COMPLEX'}

  _ATTRIBUTE_DATA_READ_FUNCTIONS = {
      0: '_ReadAttributeValueString',
      1: '_ReadAttributeValueInteger',
      2: '_ReadAttributeValueInteger',
      5: '_ReadAttributeValueDateTime',
      6: '_ReadAttributeValueBinaryData'}

  def __init__(self, debug=False, output_writer=None):
    """Initializes a MacOS keychain database file.

    Args:
      debug (Optional[bool]): True if debug information should be written.
      output_writer (Optional[OutputWriter]): output writer.
    """
    super(KeychainDatabaseFile, self).__init__(
        debug=debug, output_writer=output_writer)
    self._tables = collections.OrderedDict()

  @property
  def tables(self):
    """Retrieves the tables.

    Returns:
      list[KeychainDatabaseTable]: tables.
    """
    pass

  def _FormatRecordOffsets(self, array_of_integers):
    """Formats the record offsets.

    Args:
      array_of_integers (list[int]): array of integers.

    Returns:
      str: formatted record offsets.
    """
    pass

  def _FormatIntegerAsRecordValue(self, integer):
    """Formats an integer as a record value.

    Args:
      integer (int): integer.

    Returns:
      str: integer formatted as record value.
    """
    pass

  def _FormatIntegerAsRecordType(self, integer):
    """Formats an integer as a record type.

    Args:
      integer (int): integer.

    Returns:
      str: integer formatted as record type.
    """
    pass

  def _FormatTableOffsets(self, array_of_integers):
    """Formats the table offsets.

    Args:
      array_of_integers (list[int]): array of integers.

    Returns:
      str: formatted table offsets.
    """
    pass

  def _ReadAttributeValueBinaryData(
      self, attribute_values_data, record_offset, attribute_values_data_offset,
      attribute_value_offset, description):
    """Reads a binary data attribute value.

    Args:
      attribute_values_data (bytes): attribute values data.
      record_offset (int): offset of the record relative to the start of
          the file.
      attribute_values_data_offset (int): offset of the attribute values data
          relative to the start of the record.
      attribute_value_offset (int): offset of the attribute relative to
          the start of the record.
      description (str): description of the attribute value.

    Returns:
      bytes: binary data value or None if attribute value offset is not set.

    Raises:
      ParseError: if the attribute value cannot be read.
    """
    pass

  def _ReadAttributeValueDateTime(
      self, attribute_values_data, record_offset, attribute_values_data_offset,
      attribute_value_offset, description):
    """Reads a date time attribute value.

    Args:
      attribute_values_data (bytes): attribute values data.
      record_offset (int): offset of the record relative to the start of
          the file.
      attribute_values_data_offset (int): offset of the attribute values data
          relative to the start of the record.
      attribute_value_offset (int): offset of the attribute relative to
          the start of the record.
      description (str): description of the attribute value.

    Returns:
      str: date and time values.

    Raises:
      ParseError: if the attribute value cannot be read.
    """
    pass

  def _ReadAttributeValueInteger(
      self, attribute_values_data, record_offset, attribute_values_data_offset,
      attribute_value_offset, description):
    """Reads an integer attribute value.

    Args:
      attribute_values_data (bytes): attribute values data.
      record_offset (int): offset of the record relative to the start of
          the file.
      attribute_values_data_offset (int): offset of the attribute values data
          relative to the start of the record.
      attribute_value_offset (int): offset of the attribute relative to
          the start of the record.
      description (str): description of the attribute value.

    Returns:
      int: integer value or None if attribute value offset is not set.

    Raises:
      ParseError: if the attribute value cannot be read.
    """
    pass

  def _ReadAttributeValueString(
      self, attribute_values_data, record_offset, attribute_values_data_offset,
      attribute_value_offset, description):
    """Reads a string attribute value.

    Args:
      attribute_values_data (bytes): attribute values data.
      record_offset (int): offset of the record relative to the start of
          the file.
      attribute_values_data_offset (int): offset of the attribute values data
          relative to the start of the record.
      attribute_value_offset (int): offset of the attribute relative to
          the start of the record.
      description (str): description of the attribute value.

    Returns:
      str: string value or None if attribute value offset is not set.

    Raises:
      ParseError: if the attribute value cannot be read.
    """
    pass

  def _ReadFileHeader(self, file_object):
    """Reads the file header.

    Args:
      file_object (file): file-like object.

    Returns:
      keychain_file_header: file header.

    Raises:
      ParseError: if the file header cannot be read.
    """
    pass

  def _ReadRecord(self, tables, file_object, record_offset, record_type):
    """Reads the record.

    Args:
      tables (dict[str, KeychainDatabaseTable]): tables per name.
      file_object (file): file-like object.
      record_offset (int): offset of the record relative to the start of
          the file.
      record_type (int): record type, which should correspond to a relation
          identifier of a table defined in the schema.

    Raises:
      ParseError: if the record cannot be read.
    """
    pass

  def _ReadRecordAttributeValueOffset(
      self, file_object, file_offset, number_of_attribute_values):
    """Reads the record attribute value offsets.

    Args:
      file_object (file): file-like object.
      file_offset (int): offset of the record attribute values offsets relative
          to the start of the file.
      number_of_attribute_values (int): number of attribute values.

    Returns:
      keychain_record_attribute_value_offsets: record attribute value offsets.

    Raises:
      ParseError: if the record attribute value offsets cannot be read.
    """
    pass

  def _ReadRecordHeader(self, file_object, record_header_offset):
    """Reads the record header.

    Args:
      file_object (file): file-like object.
      record_header_offset (int): offset of the record header relative to
          the start of the file.

    Returns:
      keychain_record_header: record header.

    Raises:
      ParseError: if the record header cannot be read.
    """
    pass

  def _ReadRecordSchemaAttributes(self, tables, file_object, record_offset):
    """Reads a schema attributes (CSSM_DL_DB_SCHEMA_ATTRIBUTES) record.

    Args:
      tables (dict[str, KeychainDatabaseTable]): tables per name.
      file_object (file): file-like object.
      record_offset (int): offset of the record relative to the start of
          the file.

    Raises:
      ParseError: if the record cannot be read.
    """
    pass

  def _ReadRecordSchemaIndexes(self, tables, file_object, record_offset):
    """Reads a schema indexes (CSSM_DL_DB_SCHEMA_INDEXES) record.

    Args:
      tables (dict[str, KeychainDatabaseTable]): tables per name.
      file_object (file): file-like object.
      record_offset (int): offset of the record relative to the start of
          the file.

    Raises:
      ParseError: if the record cannot be read.
    """
    pass

  def _ReadRecordSchemaInformation(self, tables, file_object, record_offset):
    """Reads a schema information (CSSM_DL_DB_SCHEMA_INFO) record.

    Args:
      tables (dict[str, KeychainDatabaseTable]): tables per name.
      file_object (file): file-like object.
      record_offset (int): offset of the record relative to the start of
          the file.

    Raises:
      ParseError: if the record cannot be read.
    """
    pass

  def _ReadTable(self, tables, file_object, table_offset):
    """Reads the table.

    Args:
      tables (dict[str, KeychainDatabaseTable]): tables per name.
      file_object (file): file-like object.
      table_offset (int): offset of the table relative to the start of
          the file.

    Raises:
      ParseError: if the table cannot be read.
    """
    pass

  def _ReadTableHeader(self, file_object, table_header_offset):
    """Reads the table header.

    Args:
      file_object (file): file-like object.
      table_header_offset (int): offset of the table header relative to
          the start of the file.

    Returns:
      keychain_table_header: table header.

    Raises:
      ParseError: if the table header cannot be read.
    """
    pass

  def _ReadTablesArray(self, file_object, tables_array_offset):
    """Reads the tables array.

    Args:
      file_object (file): file-like object.
      tables_array_offset (int): offset of the tables array relative to
          the start of the file.

    Returns:
      dict[str, KeychainDatabaseTable]: tables per name.

    Raises:
      ParseError: if the tables array cannot be read.
    """
    pass

  def ReadFileObject(self, file_object):
    """Reads a MacOS keychain database file-like object.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the file cannot be read.
    """
    pass
