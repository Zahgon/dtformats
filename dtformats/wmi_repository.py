# -*- coding: utf-8 -*-
"""WMI Common Information Model (CIM) repository files."""

import glob
import hashlib
import logging
import os

from dtfabric import errors as dtfabric_errors
from dtfabric.runtime import data_maps as dtfabric_data_maps

from dtformats import data_format
from dtformats import errors
from dtformats import file_system


class ClassDefinitionProperty(object):
  """Class definition property.

  Attributes:
    index (int): index of the property.
    name (str): name of the property.
    qualifiers (dict[str, object]): qualifiers.
    value_data_offset (int): the property value data offset.
    value_data_type (int): the property value data type.
  """

  def __init__(self):
    """Initializes a class property."""
    super(ClassDefinitionProperty, self).__init__()
    self.index = None
    self.name = None
    self.qualifiers = {}
    self.value_data_offset = None
    self.value_data_type = None


class ClassValueDataMap(object):
  """Class value data map.

  Attributes:
    class_name (str): name of the class.
    derivation (list[str]): name of the classes this class is derived from.
    dynasty (str): name of the parent class of the parent clas or None if not
        available.
    properties (dict[str, PropertyValueDataMap]): value data maps of
        the properties.
    properties_size (int): size of the properties in value data.
    super_class_name (str): name of the parent class or None if not available.
  """

  _PROPERTY_TYPE_VALUE_DATA_SIZE = {
      0x00000002: 2,
      0x00000003: 4,
      0x00000004: 4,
      0x00000005: 8,
      0x0000000b: 2,
      0x00000010: 1,
      0x00000011: 1,
      0x00000012: 2,
      0x00000013: 4,
      0x00000014: 8,
      0x00000015: 8}

  def __init__(self):
    """Initializes a class value data map."""
    super(ClassValueDataMap, self).__init__()
    self.class_name = None
    self.derivation = []
    self.dynasty = None
    self.properties = {}
    self.properties_size = 0
    self.super_class_name = None

  def Build(self, class_definitions):
    """Builds the class map from the class definitions.

    Args:
      class_definitions (list[ClassDefinition]): the class definition and its
          parent class definitions.

    Raises:
      ParseError: if the class map cannot be build.
    """
    pass


class IndexBinaryTreePage(object):
  """Index binary-tree page.

  Attributes:
    keys (list[str]): index binary-tree keys.
    number_of_keys (int): number of keys.
    page_key_segments (list[bytes]): page key segments.
    page_type (int): page type.
    page_value_offsets (list[int]): page value offsets.
    page_values (list[bytes]): page values.
    root_page_number (int): root page number.
    sub_pages (list[int]): sub page numbers.
  """

  def __init__(self):
    """Initializes an index binary-tree page."""
    super(IndexBinaryTreePage, self).__init__()
    self.keys = []
    self.number_of_keys = None
    self.page_key_segments = []
    self.page_type = None
    self.page_value_offsets = None
    self.page_values = []
    self.root_page_number = None
    self.sub_pages = []


class MappingTable(object):
  """Mapping table."""

  def __init__(self, mapping_table):
    """Initializes a mapping table.

    Args:
      mapping_table (mapping_table): mapping table.
    """
    super(MappingTable, self).__init__()
    self._mapping_table = mapping_table

  def ResolveMappedPageNumber(self, mapped_page_number):
    """Resolves a mapped page number.

    Args:
      mapped_page_number (int): mapped page number.

    Returns:
      int: (physical) page number.
    """
    pass


class ObjectsDataPage(object):
  """An objects data page.

  Attributes:
    page_offset (int): offset of the page relative to the start of the file.
  """

  def __init__(self, page_offset):
    """Initializes an objects data page.

    Args:
      page_offset (int): offset of the page relative to the start of the file.
    """
    super(ObjectsDataPage, self).__init__()
    self._object_descriptors = []

    self.page_offset = page_offset

  def AppendObjectDescriptor(self, object_descriptor):
    """Appends an object descriptor.

    Args:
      object_descriptor (cim_object_descriptor): object descriptor.
    """
    pass

  def GetObjectDescriptor(self, record_identifier, data_size):
    """Retrieves a specific object descriptor.

    Args:
      record_identifier (int): object record identifier.
      data_size (int): object record data size.

    Returns:
      cim_object_descriptor: an object descriptor or None.
    """
    pass


class ObjectRecord(object):
  """Object record.

  Attributes:
    data (bytes): object record data.
    data_type (str): object record data type.
    offset (int): offset of the record data.
  """

  def __init__(self, data_type, data, offset=0):
    """Initializes an object record.

    Args:
      data_type (str): object record data type.
      data (bytes): object record data.
      offset (int): offset of the record data.
    """
    super(ObjectRecord, self).__init__()
    self.data = data
    self.data_type = data_type
    self.offset = offset


class PropertyValueDataMap(object):
  """Property value data map.

  Attributes:
    data_type (int): property value data type.
    name (str): name of the property.
    offset (int): offset of the property in value data.
    size (int): size of the property in value data.
    type_qualifier (str): type qualifier of the property.
  """

  def __init__(self, name, data_type, offset, size):
    """Initializes a property value data map.

    Args:
      name (str): name of the property.
      data_type (int): property value data type.
      offset (int): offset of the property in value data.
      size (int): size of the property in value data.
    """
    super(PropertyValueDataMap, self).__init__()
    self.data_type = data_type
    self.name = name
    self.offset = offset
    self.size = size
    self.type_qualifier = None


class IndexBinaryTreeFile(data_format.BinaryDataFile):
  """Index binary-tree (Index.btr) file."""

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric and dtFormats definition files.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile('wmi_repository.yaml')

  _DEBUG_INFORMATION = data_format.BinaryDataFile.ReadDebugInformationFile(
      'wmi_repository.debug.yaml', custom_format_callbacks={
          'page_type': '_FormatIntegerAsPageType'})

  _PAGE_SIZE = 8192

  _STRING = _FABRIC.CreateDataTypeMap('string')

  _PAGE_TYPES = {
      0xaccc: 'Is active',
      0xaddd: 'Is administrative',
      0xbadd: 'Is deleted'}

  _KEY_SEGMENT_SEPARATOR = '\\'

  def __init__(self, debug=False, output_writer=None):
    """Initializes an index binary-tree file.

    Args:
      debug (Optional[bool]): True if debug information should be written.
      output_writer (Optional[OutputWriter]): output writer.
    """
    super(IndexBinaryTreeFile, self).__init__(
        debug=debug, output_writer=output_writer)
    self._unavailable_page_numbers = set([0, 0xffffffff])

  def _DebugPrintPageBody(self, page_body):
    """Prints page body debug information.

    Args:
      page_body (cim_page_body): page body.
    """
    pass

  def _FormatIntegerAsPageNumber(self, integer):
    """Formats an integer as a page number.

    Args:
      integer (int): integer.

    Returns:
      str: integer formatted as a page number.
    """
    pass

  def _FormatIntegerAsPageType(self, integer):
    """Formats an integer as a page type.

    Args:
      integer (int): integer.

    Returns:
      str: integer formatted as a page type.
    """
    pass

  def _ReadPage(self, file_object, file_offset):
    """Reads a page.

    Args:
      file_object (file): a file-like object.
      file_offset (int): offset of the page relative to the start of the file.

    Return:
      IndexBinaryTreePage: an index binary-tree page.

    Raises:
      ParseError: if the page cannot be read.
    """
    pass

  def _ReadPageHeader(self, file_offset, page_header_data):
    """Reads a page header.

    Args:
      file_offset (int): offset of the page header relative to the start of
          the file.
      page_header (bytes): page header data.

    Returns:
      page_header: page header.

    Raises:
      ParseError: if the name cannot be read.
    """
    pass

  def _ReadPageKeyData(self, index_binary_tree_page, page_body):
    """Reads page key data.

    Args:
      index_binary_tree_page (IndexBinaryTreePage): index binary-tree page.
      page_body (cim_page_body): page body.

    Raises:
      ParseError: if the page key data cannot be read.
    """
    pass

  def _ReadPageValueData(self, index_binary_tree_page, page_body):
    """Reads page value data.

    Args:
      index_binary_tree_page (IndexBinaryTreePage): index binary-tree page.
      page_body (cim_page_body): page body.

    Raises:
      ParseError: if the page value data cannot be read.
    """
    pass

  def GetPage(self, page_number):
    """Retrieves a specific page.

    Args:
      page_number (int): page number.

    Returns:
      IndexBinaryTreePage: an index binary-tree page or None.
    """
    pass

  def ReadFileObject(self, file_object):
    """Reads an index binary-tree file-like object.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the file cannot be read.
    """
    pass


class MappingFile(data_format.BinaryDataFile):
  """Mappings (*.map) file.

  Attributes:
    format_version (int): format version of the mapping file.
    sequence_number (int): sequence number.
  """

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric and dtFormats definition files.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile('wmi_repository.yaml')

  _DEBUG_INFORMATION = data_format.BinaryDataFile.ReadDebugInformationFile(
      'wmi_repository.debug.yaml', custom_format_callbacks={
          'page_number': '_FormatIntegerAsPageNumber'})

  def __init__(self, debug=False, output_writer=None):
    """Initializes a mappings file.

    Args:
      debug (Optional[bool]): True if debug information should be written.
      output_writer (Optional[OutputWriter]): output writer.
    """
    super(MappingFile, self).__init__(debug=debug, output_writer=output_writer)
    self._mapping_table1 = None
    self._mapping_table2 = None
    self._unavailable_page_numbers = set([0xffffffff])

    self.format_version = None
    self.sequence_number = None

  def _DebugPrintMappingTable(self, mapping_table):
    """Prints a mapping table debug information.

    Args:
      mapping_table (mapping_table): mapping table.
    """
    pass

  def _DebugPrintUnknownTable(self, unknown_table):
    """Prints a unknown table debug information.

    Args:
      unknown_table (unknown_table): mapping table.
    """
    pass

  def _FormatIntegerAsPageNumber(self, integer):
    """Formats an integer as a page number.

    Args:
      integer (int): integer.

    Returns:
      str: integer formatted as a page number.
    """
    pass

  def _ReadDetermineFormatVersion(self, file_object):
    """Reads the file footer to determine the format version.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the file footer cannot be read.
    """
    pass

  def _ReadFileFooter(self, file_object):
    """Reads the file footer.

    Args:
      file_object (file): file-like object.
      format_version (Optional[int]): format version.

    Returns:
      cim_map_footer: file footer.

    Raises:
      ParseError: if the file footer cannot be read.
    """
    pass

  def _ReadFileHeader(self, file_object, format_version=None):
    """Reads the file header.

    Args:
      file_object (file): file-like object.
      format_version (Optional[int]): format version.

    Returns:
      cim_map_header: file header.

    Raises:
      ParseError: if the file header cannot be read.
    """
    pass

  def _ReadMappingTable(self, file_object):
    """Reads the mapping tables.

    Args:
      file_object (file): file-like object.

    Returns:
      mapping_table: mapping table.

    Raises:
      ParseError: if the mappings cannot be read.
    """
    pass

  def _ReadUnknownTable(self, file_object):
    """Reads the unknown tables.

    Args:
      file_object (file): file-like object.

    Returns:
      unknown_table: unknown table.

    Raises:
      ParseError: if the unknowns cannot be read.
    """
    pass

  def GetIndexMappingTable(self):
    """Retrieves the index mapping table.

    Returns:
      MappingTable: index mapping table.
    """
    pass

  def GetObjectsMappingTable(self):
    """Retrieves the objects mapping table.

    Returns:
      MappingTable: objects mapping table.
    """
    pass

  def ReadFileObject(self, file_object):
    """Reads a mappings file-like object.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the file cannot be read.
    """
    pass


class ObjectsDataFile(data_format.BinaryDataFile):
  """An objects data (Objects.data) file."""

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric and dtFormats definition files.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile('wmi_repository.yaml')

  _DEBUG_INFORMATION = data_format.BinaryDataFile.ReadDebugInformationFile(
      'wmi_repository.debug.yaml', custom_format_callbacks={
          'offset': '_FormatIntegerAsOffset'})

  _EMPTY_OBJECT_DESCRIPTOR = b'\x00' * 16

  _PAGE_SIZE = 8192

  def _ReadObjectDescriptor(self, file_object):
    """Reads an object descriptor.

    Args:
      file_object (file): a file-like object.

    Returns:
      cim_object_descriptor: an object descriptor or None if the object
          descriptor is empty.

    Raises:
      ParseError: if the object descriptor cannot be read.
    """
    pass

  def _ReadObjectDescriptors(self, file_object, objects_page):
    """Reads object descriptors.

    Args:
      file_object (file): a file-like object.
      objects_page (ObjectsDataPage): objects data page.

    Raises:
      ParseError: if the object descriptor cannot be read.
    """
    pass

  def _ReadPage(self, file_object, file_offset, is_data_page):
    """Reads a page.

    Args:
      file_object (file): a file-like object.
      file_offset (int): offset of the page relative to the start of the file.
      is_data_page (bool): True if the page is a data page.

    Raises:
      ParseError: if the page cannot be read.

    Returns:
      ObjectsDataPage: objects data page or None.
    """
    pass

  def GetPage(self, page_number, is_data_page):
    """Retrieves a specific page.

    Args:
      page_number (int): page number.
      is_data_page (bool): True if the page is a data page.

    Returns:
      ObjectsDataPage: objects data page or None.
    """
    pass

  def ReadFileObject(self, file_object):
    """Reads an objects data file-like object.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the file cannot be read.
    """
    pass

  def ReadObjectRecordDataSegment(self, objects_page, data_offset, data_size):
    """Reads a data segment of an object record.

    Args:
      objects_page (ObjectsDataPage): objects data page.
      data_offset (int): offset of the object record data relative to
          the start of the page.
      data_size (int): object record data size.

    Returns:
      bytes: object record data segment.

    Raises:
      ParseError: if the object record data segment cannot be read.
    """
    pass


class RepositoryFile(data_format.BinaryDataFile):
  """Repository file."""

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric and dtFormats definition files.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile('wmi_repository.yaml')

  _DEBUG_INFORMATION = data_format.BinaryDataFile.ReadDebugInformationFile(
      'wmi_repository.debug.yaml', custom_format_callbacks={
          'offset': '_FormatIntegerAsOffset'})

  _DEBUG_INFO_INSTANCE_ROOT_NODE = [
      ('child_objects_root_node_offset', 'Child objects root node offset',
       '_FormatIntegerAsOffset'),
      ('name_node_offset', 'Name node offset', '_FormatIntegerAsOffset'),
      ('instance_branch_node_offset', 'Instance branch node offset',
       '_FormatIntegerAsOffset'),
      ('unknown1', 'Unknown1', '_FormatIntegerAsDecimal'),
      ('child_objects_list_node_offset', 'Child objects list node offset',
       '_FormatIntegerAsOffset'),
      ('unknown2', 'Unknown2', '_FormatIntegerAsOffset'),
      ('unknown_node5_offset', 'Unknown node 5 offset',
       '_FormatIntegerAsOffset'),
      ('footer', 'Footer', '_FormatDataInHexadecimal')]

  def __init__(self, debug=False, output_writer=None):
    """Initializes a repository file.

    Args:
      debug (Optional[bool]): True if debug information should be written.
      output_writer (Optional[OutputWriter]): output writer.
    """
    super(RepositoryFile, self).__init__(
        debug=debug, output_writer=output_writer)
    self._root_namespace_node_offset = None
    self._system_class_definition_root_node_offset = None

  def _ReadChildObjectsList(self, file_object, list_node_offset):
    """Reads a child objects list.

    Args:
      file_object (file): file-like object.
      list_node_offset (int): offset of the list node relative to the start
          of the file.

    Yields:
      int: element value offset.
    """
    pass

  def _ReadChildObjectsListNode(self, block_data, file_offset):
    """Reads a child objects list node.

    Args:
      block_data (bytes): block data.
      file_offset (int): offset of the node cell relative to the start of
          the file.

    Returns:
      cim_rep_child_objects_list_node: child objects list node.

    Raises:
      ParseError: if the child objects list node cannot be read.
    """
    pass

  def _ReadChildObjectsListElementNode(self, block_data, file_offset):
    """Reads a child objects list element node.

    Args:
      block_data (bytes): block data.
      file_offset (int): offset of the node cell relative to the start of
          the file.

    Returns:
      cim_rep_child_objects_list_element_node: child objects list element node.

    Raises:
      ParseError: if the list element node cannot be read.
    """
    pass

  def _ReadChildObjectsTree(self, file_object, root_node_offset):
    """Reads a child objects tree.

    Args:
      file_object (file): file-like object.
      root_node_offset (int): offset of the root node relative to the start of
          the file.

    Yields:
      int: leaf value offset.
    """
    pass

  # TODO: rename
  def _ReadChildObjectsTreeBranchNode(self, block_data, file_offset):
    """Reads a child objects tree branch node.

    Args:
      block_data (bytes): block data.
      file_offset (int): offset of the node cell relative to the start of
          the file.

    Returns:
      cim_rep_child_objects_branch_node: child objects branch node.

    Raises:
      ParseError: if the child objects branch node cannot be read.
    """
    pass

  def _ReadChildObjectsTreeLeafNode(self, block_data, file_offset):
    """Reads a child objects tree leaf node.

    Args:
      block_data (bytes): block data.
      file_offset (int): offset of the node cell relative to the start of
          the file.

    Returns:
      cim_rep_child_objects_leaf_node: child objects leaf node.

    Raises:
      ParseError: if the child objects leaf node cannot be read.
    """
    pass

  # TODO: rename
  def _ReadChildObjectsTreeRootNode(self, block_data, file_offset):
    """Reads a child objects tree root node.

    Args:
      block_data (bytes): block data.
      file_offset (int): offset of the node cell relative to the start of
          the file.

    Returns:
      cim_rep_child_objects_root_node: child objects root node.

    Raises:
      ParseError: if the child objects root node cannot be read.
    """
    pass

  # TODO: rename
  def _ReadClassDefinitionBranchNode(self, block_data, file_offset):
    """Reads a class definition branch node.

    Args:
      block_data (bytes): block data.
      file_offset (int): offset of the node cell relative to the start of
          the file.

    Returns:
      cim_rep_class_definition_branch_node: class definition branch node.

    Raises:
      ParseError: if the class definition branch node cannot be read.
    """
    pass

  def _ReadClassDefinitionLeafNode(self, block_data, file_offset):
    """Reads a class definition leaf node.

    Args:
      block_data (bytes): block data.
      file_offset (int): offset of the node cell relative to the start of
          the file.

    Returns:
      cim_rep_class_definition_leaf_node: class definition leaf node.

    Raises:
      ParseError: if the class definition leaf node cannot be read.
    """
    pass

  def _ReadClassDefinitionRootNode(self, block_data, file_offset):
    """Reads a class definition root node.

    Args:
      block_data (bytes): block data.
      file_offset (int): offset of the node cell relative to the start of
          the file.

    Returns:
      cim_rep_class_definition_root_node: class definition root node.

    Raises:
      ParseError: if the class definition root node cannot be read.
    """
    pass

  def _ReadFileHeader(self, file_object):
    """Reads a file header.

    Args:
      file_object (file): file-like object.

    Returns:
      cim_rep_file_header: file header.

    Raises:
      ParseError: if the file header cannot be read.
    """
    pass

  def _ReadInstanceBranchNode(self, block_data, file_offset):
    """Reads an instance branch node.

    Args:
      block_data (bytes): block data.
      file_offset (int): offset of the node cell relative to the start of
          the file.

    Returns:
      cim_rep_instance_branch_node: instance branch node.

    Raises:
      ParseError: if the instance branch node cannot be read.
    """
    pass

  def _ReadInstanceLeafNode(self, block_data, file_offset):
    """Reads an instance leaf node.

    Args:
      block_data (bytes): block data.
      file_offset (int): offset of the node cell relative to the start of
          the file.

    Returns:
      cim_rep_instance_leaf_node: instance leaf node.

    Raises:
      ParseError: if the instance leaf node cannot be read.
    """
    pass

  def _ReadInstanceLeafValueNode(self, block_data, file_offset):
    """Reads an instance leaf value node.

    Args:
      block_data (bytes): block data.
      file_offset (int): offset of the node cell relative to the start of
          the file.

    Returns:
      cim_rep_instance_leaf_value_node: instance leaf value node.

    Raises:
      ParseError: if the instance leaf value node cannot be read.
    """
    pass

  def _ReadInstanceRootNode(self, block_data, file_offset):
    """Reads an instance root node.

    Args:
      block_data (bytes): block data.
      file_offset (int): offset of the node cell relative to the start of
          the file.

    Returns:
      cim_rep_instance_root_node: instance root node.

    Raises:
      ParseError: if the instance root node cannot be read.
    """
    pass

  def _ReadNameNode(self, block_data, file_offset):
    """Reads a name node.

    Args:
      block_data (bytes): block data.
      file_offset (int): offset of the node cell relative to the start of
          the file.

    Returns:
      cim_rep_name_node: name node.

    Raises:
      ParseError: if the name node cannot be read.
    """
    pass

  def _ReadNodeBinHeader(self, file_object, file_offset):
    """Reads a node bin header.

    Args:
      file_object (file): file-like object.
      file_offset (int): offset of the node cell relative to the start of
          the file.

    Returns:
      cim_rep_node_bin_header: node bin header.

    Raises:
      ParseError: if the node bin header cannot be read.
    """
    pass

  def _ReadNodeCell(self, file_object, file_offset, cell_number=None):
    """Reads a node cell.

    Args:
      file_object (file): file-like object.
      file_offset (int): offset of the node cell relative to the start of
          the file.
      cell_number (Optional[int]): cell number.

    Returns:
      cim_rep_node_cell: node cell.

    Raises:
      ParseError: if the node cell cannot be read.
    """
    pass

  def _ReadUnknownNode5(self, block_data, file_offset):
    """Reads an unknown node 5.

    Args:
      block_data (bytes): block data.
      file_offset (int): offset of the node cell relative to the start of
          the file.

    Returns:
      cim_rep_unknown_node5: unknown node.

    Raises:
      ParseError: if the unknown node cannot be read.
    """
    pass

  def _ReadClassDefinition(self, file_object, branch_node_offset):
    """Reads a class definition.

    Args:
      file_object (file): file-like object.
      branch_node_offset (int): offset of the branch node relative to the start
          of the file.

    Returns:
      ClassDefinition: class definition.
    """
    pass

  def _ReadClassDefinitionInstance(self, file_object, root_node_offset):
    """Reads an instance from a class definition.

    Args:
      file_object (file): file-like object.
      root_node_offset (int): offset of the root node relative to the start of
          the file.

    Return:
      Instance: instance.
    """

  def _ReadClassDefinitionHierarchy(self, file_object, root_node_offset):
    """Reads the class definition hierarchy.

    Args:
      file_object (file): file-like object.
      root_node_offset (int): offset of the root node relative to the start of
          the file.

    Yields:
      Instance: instance.
    """
    pass

  def _ReadInstance(self, file_object, branch_node_offset):
    """Reads an instance.

    Args:
      file_object (file): file-like object.
      branch_node_offset (int): offset of the branch node relative to the start
          of the file.

    Returns:
      Instance: instance.
    """
    pass

  def _ReadInstanceHierarchy(self, file_object, root_node_offset):
    """Reads an instance hierarchy.

    Args:
      file_object (file): file-like object.
      root_node_offset (int): offset of the root node relative to the start of
          the file.

    Yields:
      Instance: instance.
    """
    pass

  def _ReadNamespaceInstanceHierarchy(
      self, file_object, root_node_offset, parent_namespace_segments):
    """Reads a namespace instance hierarchy.

    Args:
      file_object (file): file-like object.
      root_node_offset (int): offset of the root node relative to the start of
          the file.
      parent_namespace_segments (list[str]): segments of the parent namespace.

    Yields:
      Instance: instance.
    """
    pass

  def ReadClassDefinitions(self):
    """Reads class definitions.

    Yields:
      Instance: instance.
    """
    pass

  def ReadInstances(self):
    """Reads instances.

    Yields:
      Instance: instance.
    """
    pass

  def ReadNamespaces(self):
    """Reads namespace instances.

    Yields:
      Instance: instance.
    """
    pass

  def ReadFileObject(self, file_object):
    """Reads a mappings file-like object.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the file cannot be read.
    """
    pass


class CIMObject(data_format.BinaryDataFormat):
  """CIM object."""

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric definition file.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile('wmi_repository.yaml')

  _CIM_DATA_TYPES = _FABRIC.CreateDataTypeMap('cim_data_types')

  def _DebugPrintCIMString(self, cim_string, description):
    """Prints CIM string information.

    Args:
      cim_string (cim_string): CIM string.
      description (str): description of the structure.
    """
    pass

  def _FormatIntegerAsDataType(self, integer):
    """Formats an integer as a data type.

    Args:
      integer (int): integer.

    Returns:
      str: integer formatted as a data type.
    """
    pass

  def _ReadCIMString(
      self, string_offset, record_data, record_data_offset, description):
    """Reads a CIM string.

    Args:
      string_offset (int): string offset.
      record_data (bytes): record data.
      record_data_offset (int): offset of the string data relative to
          the start of the record data.
      description (str): description of the structure.

    Returns:
      str: string.

    Raises:
      ParseError: if the qualifier value cannot be read.
    """
    pass


class ClassDefinition(CIMObject):
  """Class definition.

  Attributes:
    name (str): name of the class.
    properties (dict[str, ClassDefinitionProperty]): properties.
    qualifiers (dict[str, object]): qualifiers.
    super_class_name (str): name of the parent class.
  """

  _DEBUG_INFO_CLASS_DEFINITION_BLOCK = [
      ('unknown1', 'Unknown1', '_FormatIntegerAsDecimal'),
      ('name_offset', 'Name offset', '_FormatIntegerAsOffset'),
      ('default_value_size', 'Default value size', '_FormatIntegerAsDecimal'),
      ('super_class_name_block_size', 'Super class name block size',
       '_FormatIntegerAsDecimal'),
      ('super_class_name_block_data', 'Super class name block data',
       '_FormatDataInHexadecimal'),
      ('qualifiers_block_size', 'Qualifiers block size',
       '_FormatIntegerAsDecimal'),
      ('qualifiers_block_data', 'Qualifiers block data',
       '_FormatDataInHexadecimal'),
      ('number_of_property_descriptors', 'Number of property descriptors',
       '_FormatIntegerAsDecimal'),
      ('property_descriptors', 'Property descriptors',
       '_FormatArrayOfPropertyDescriptors'),
      ('default_value_data', 'Default value data', '_FormatDataInHexadecimal'),
      ('values_data_size', 'Values data size',
       '_FormatIntegerAsPropertiesBlockSize'),
      ('values_data', 'Values data', '_FormatDataInHexadecimal')]

  _DEBUG_INFO_QUALIFIER_DESCRIPTOR = [
      ('name_offset', 'Name offset', '_FormatIntegerAsOffset'),
      ('unknown1', 'Unknown1', '_FormatIntegerAsHexadecimal2'),
      ('value_data_type', 'Value data type', '_FormatIntegerAsDataType'),
      ('value_boolean', 'Value', '_FormatIntegerAsDecimal'),
      ('value_floating_point', 'Value', '_FormatFloatingPoint'),
      ('value_integer', 'Value', '_FormatIntegerAsDecimal'),
      ('value_offset', 'Value offset', '_FormatIntegerAsOffset')]

  _DEBUG_INFO_PROPERTY_DEFINITION = [
      ('value_data_type', '  Value data type', '_FormatIntegerAsDataType'),
      ('index', '  Index', '_FormatIntegerAsDecimal'),
      ('value_data_offset', '  Value data offset', '_FormatIntegerAsOffset'),
      ('level', '  Level', '_FormatIntegerAsDecimal'),
      ('qualifiers_block_size', '  Qualifiers block size',
       '_FormatIntegerAsDecimal'),
      ('qualifiers_block_data', '  Qualifiers block data',
       '_FormatDataInHexadecimal'),
      ('value_boolean', '  Value', '_FormatIntegerAsDecimal'),
      ('value_floating_point', '  Value', '_FormatFloatingPoint'),
      ('value_integer', '  Value', '_FormatIntegerAsDecimal'),
      ('value_offset', '  Value offset', '_FormatIntegerAsOffset')]

  _PREDEFINED_NAMES = {
      1: 'key',
      3: 'read',
      4: 'write',
      6: 'provider',
      7: 'dynamic',
      10: 'type'}

  def __init__(self, debug=False, output_writer=None):
    """Initializes a class definition.

    Args:
      debug (Optional[bool]): True if debug information should be written.
      output_writer (Optional[OutputWriter]): output writer.
    """
    super(ClassDefinition, self).__init__(
        debug=debug, output_writer=output_writer)
    self.name = None
    self.super_class_name = None
    self.properties = {}
    self.qualifiers = {}

  def _FormatArrayOfPropertyDescriptors(self, array_of_property_descriptors):
    """Formats an array of property descriptors.

    Args:
      array_of_property_descriptors (list[property_descriptor]): array of
          property descriptors.

    Returns:
      str: formatted array of property descriptors.
    """
    pass

  def _FormatIntegerAsPropertiesBlockSize(self, integer):
    """Formats an integer as a properties block size.

    Args:
      integer (int): integer.

    Returns:
      str: integer formatted as a properties block size.
    """
    pass

  def _ReadClassDefinitionMethods(self, class_definition_data):
    """Reads a class definition methods.

    Args:
      class_definition_data (bytes): class definition data.

    Raises:
      ParseError: if the class definition cannot be read.
    """
    pass

  def _ReadClassDefinitionPropertyDefinition(
      self, property_index, definition_offset, values_data, values_data_offset):
    """Reads a class definition property definition.

    Args:
      property_index (int): property index.
      definition_offset (int): definition offset.
      values_data (bytes): values data.
      values_data_offset (int): offset of the values data relative to the start
          of the record data.

    Returns:
      property_definition: property definition.

    Raises:
      ParseError: if the property name cannot be read.
    """
    pass

  def _ReadClassDefinitionPropertyName(
      self, property_index, name_offset, values_data, values_data_offset):
    """Reads a class definition property name.

    Args:
      property_index (int): property index.
      name_offset (int): name offset.
      values_data (bytes): values data.
      values_dataoffset (int): offset of the values data relative to the start
          of the record data.

    Returns:
      str: property name.

    Raises:
      ParseError: if the property name cannot be read.
    """
    pass

  def _ReadClassDefinitionProperties(
      self, property_descriptors, values_data, values_data_offset):
    """Reads class definition properties.

    Args:
      property_descriptors (list[property_descriptor]): property descriptors.
      values_data (bytes): properties data.
      values_data_offset (int): offset of the values data relative to the start
          of the record data.

    Returns:
      dict[str, ClassDefinitionProperty]: properties.

    Raises:
      ParseError: if the properties cannot be read.
    """
    pass

  def _ReadQualifierName(
      self, qualifier_index, name_offset, values_data, values_data_offset):
    """Reads a qualifier name.

    Args:
      qualifier_index (int): qualifier index.
      name_offset (int): name offset.
      values_data (bytes): values data.
      values_data_offset (int): offset of the values data relative to the start
          of the record data.

    Returns:
      str: qualifier name.

    Raises:
      ParseError: if the qualifier name cannot be read.
    """
    pass

  def _ReadQualifiers(
      self, qualifiers_data, qualifiers_data_offset, values_data,
      values_data_offset):
    """Reads qualifiers.

    Args:
      qualifiers_data (bytes): qualifiers data.
      qualifiers_data_offset (int): offset of the qualifiers data relative
          to the start of the record data.
      values_data (bytes): values data.
      values_data_offset (int): offset of the values data relative to the start
          of the record data.

    Returns:
      dict[str, object]: qualifier names and values.

    Raises:
      ParseError: if the qualifiers cannot be read.
    """
    pass

  def DebugPrint(self):
    """Prints class definition information."""
    pass

  def IsAbstract(self):
    """Determines if the class is abstract.

    Returns:
      bool: True if abstract, False otherwise.
    """
    pass

  def ReadClassDefinitionBlock(
      self, class_definition_data, record_data_offset=0):
    """Reads a class definition block.

    Args:
      class_definition_data (bytes): class definition data.
      record_data_offset (Optional[int]): offset of the class definition data
          relative to the start of the record data.

    Raises:
      ParseError: if the class definition cannot be read.
    """
    pass

    # TODO: complete handling methods
    # data_offset = (
    #     12 + (class_definition_object_record.super_class_name_size * 2) +
    #     class_definition_object_record.class_definition_block_size)

    # if data_offset < len(object_record_data):
    #   if self._debug:
    #     self._DebugPrintData('Methods data', object_record_data[data_offset:])

    #   self._ReadClassDefinitionMethods(object_record_data[data_offset:])


class ClassDefinitionReference(CIMObject):
  """Class definition reference.

  Attributes:
    data (bytes): instance block data.
    offset (int): offset of the instance block data.
    super_class_name (str): name of the parent class.
  """

  _DEBUG_INFO_CLASS_DEFINITION_OBJECT_RECORD = [
      ('super_class_name_size', 'Super class name size',
       '_FormatIntegerAsDecimal'),
      ('super_class_name', 'Super class name', '_FormatString'),
      ('date_time', 'Unknown date and time', '_FormatIntegerAsFiletime'),
      ('class_definition_block_size', 'Class definition block size',
       '_FormatIntegerAsDecimal'),
      ('class_definition_block_data', 'Class definition block data',
       '_FormatDataInHexadecimal')]

  def __init__(self, debug=False, output_writer=None):
    """Initializes an instance reference.

    Args:
      debug (Optional[bool]): True if debug information should be written.
      output_writer (Optional[OutputWriter]): output writer.
    """
    super(ClassDefinitionReference, self).__init__()
    self.data = None
    self.offset = None
    self.super_class_name = None

  def ReadObjectRecord(self, object_record_data):
    """Reads an instance reference from object record data.

    Args:
      object_record_data (bytes): object record data.

    Raises:
      ParseError: if the instance reference cannot be read.
    """
    pass


class InstanceReference(CIMObject):
  """Instance reference.

  Attributes:
    class_name(str): class name.
    class_name_hash (str): hash of the class name.
    data (bytes): instance block data.
    offset (int): offset of the instance block data.
  """

  _DEBUG_INFO_INSTANCE_OBJECT_RECORD = [
      ('class_name_hash', 'Class name hash', '_FormatString'),
      ('date_time1', 'Unknown date and time1', '_FormatIntegerAsFiletime'),
      ('date_time2', 'Unknown date and time2', '_FormatIntegerAsFiletime'),
      ('instance_block_size', 'Instance block size', '_FormatIntegerAsDecimal'),
      ('instance_block_data', 'Instance block data',
       '_FormatDataInHexadecimal')]

  def __init__(self, format_version, debug=False, output_writer=None):
    """Initializes an instance reference.

    Args:
      format_version (str): format version.
      debug (Optional[bool]): True if debug information should be written.
      output_writer (Optional[OutputWriter]): output writer.
    """
    super(InstanceReference, self).__init__()
    self._format_version = format_version
    self.class_name = None
    self.class_name_hash = None
    self.data = None
    self.offset = None

  def ReadObjectRecord(self, object_record_data):
    """Reads an instance reference from object record data.

    Args:
      object_record_data (bytes): object record data.

    Raises:
      ParseError: if the instance reference cannot be read.
    """
    pass


class Instance(CIMObject):
  """Instance.

  Attributes:
    class_name (str): class name.
    class_name_hash (str): hash of the class name.
    namespace (str): namespace.
    properties (dict[str, object]): instance property names and values.
  """

  _DEBUG_INFO_INSTANCE_BLOCK = [
      ('class_name_offset', 'Class name offset', '_FormatIntegerAsOffset'),
      ('unknown1', 'Unknown1', '_FormatIntegerAsHexadecimal2'),
      ('property_state_bits', 'Property state bits',
       '_FormatDataInHexadecimal'),
      ('property_values_data', 'Property values data',
       '_FormatDataInHexadecimal'),
      ('qualifiers_block_size', 'Qualifiers block size',
       '_FormatIntegerAsDecimal'),
      ('qualifiers_block_data', 'Qualifiers block data',
       '_FormatDataInHexadecimal'),
      ('dynamic_block_type', 'Dynamic block type', '_FormatIntegerAsDecimal'),
      ('dynamic_block_value1', 'Dynamic block value1',
       '_FormatIntegerAsHexadecimal8')]

  _DEBUG_INFO_DYNAMIC_TYPE2_HEADER = [
      ('number_of_entries', 'Number of entries', '_FormatIntegerAsDecimal')]

  _DEBUG_INFO_DYNAMIC_TYPE2_ENTRY = [
      ('data_size', 'Data size', '_FormatIntegerAsDecimal'),
      ('data', 'Data', '_FormatDataInHexadecimal')]

  _FIXED_SIZE_VALUE_DATA_TYPES = frozenset([
      0x00000002, 0x00000003, 0x00000004, 0x00000005, 0x0000000b, 0x00000010,
      0x00000011, 0x00000012, 0x00000013, 0x00000014, 0x00000015])

  _STRING_VALUE_DATA_TYPES = frozenset([0x00000008, 0x00000065, 0x00000066])

  def __init__(self, debug=False, output_writer=None):
    """Initializes an instance.

    Args:
      debug (Optional[bool]): True if debug information should be written.
      output_writer (Optional[OutputWriter]): output writer.
    """
    super(Instance, self).__init__(debug=debug, output_writer=output_writer)
    self.class_name = None
    self.class_name_hash = None
    self.namespace = None
    self.properties = {}

  def DebugPrint(self):
    """Prints instance information."""
    pass

  def ReadInstanceBlockData(
      self, class_value_data_map, instance_data, record_data_offset=0):
    """Reads the instance block data.

    Args:
      class_value_data_map (ClassValueDataMap): the class value data map.
      instance_data (bytes): instance data.
      record_data_offset (Optional[int]): offset of the class definition data
          relative to the start of the record data.

    Raises:
      ParseError: if the instance block data cannot be read.
    """
    pass


class Registration(CIMObject):
  """Registration.

  Attributes:
    name (str): name of the registration.
  """

  _DEBUG_INFO_REGISTRATION_OBJECT_RECORD = [
      ('name_space_string_size', 'Name space string size',
       '_FormatIntegerAsDecimal'),
      ('name_space_string', 'Name space string', '_FormatString'),
      ('class_name_string_size', 'Class name string size',
       '_FormatIntegerAsDecimal'),
      ('class_name_string', 'Class name string', '_FormatString'),
      ('instance_name_string_size', 'Instance name string size',
       '_FormatIntegerAsDecimal'),
      ('instance_name_string', 'Instance name string', '_FormatString'),
      ('index_key_string_size', 'Index key string size',
       '_FormatIntegerAsDecimal'),
      ('index_key_string', 'Index key string', '_FormatString')]

  def __init__(self, debug=False, output_writer=None):
    """Initializes a registration.

    Args:
      debug (Optional[bool]): True if debug information should be written.
      output_writer (Optional[OutputWriter]): output writer.
    """
    super(Registration, self).__init__(debug=debug, output_writer=output_writer)
    self.name = None

  def ReadObjectRecord(self, object_record_data):
    """Reads a registration from object record data.

    Args:
      object_record_data (bytes): object record data.

    Raises:
      ParseError: if the registration cannot be read.
    """
    pass


class CIMRepository(data_format.BinaryDataFormat):
  """A CIM repository.

  Attributes:
    format_version (str): format version.
  """

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric definition file.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile('wmi_repository.yaml')

  _KEY_SEGMENT_SEPARATOR = '\\'
  _KEY_VALUE_SEPARATOR = '.'

  _KEY_VALUE_PAGE_NUMBER_INDEX = 1
  _KEY_VALUE_RECORD_IDENTIFIER_INDEX = 2
  _KEY_VALUE_DATA_SIZE_INDEX = 3

  _COMMON_NAMESPACES = [
      '__SystemClass',
      'ROOT',
      'ROOT\\Appv',
      'ROOT\\CIMV2',
      'ROOT\\CIMV2\\Applications',
      'ROOT\\CIMV2\\Applications\\MicrosoftIE',
      'ROOT\\CIMV2\\mdm',
      'ROOT\\CIMV2\\mdm\\dmmap',
      'ROOT\\CIMV2\\power',
      'ROOT\\CIMV2\\Security',
      'ROOT\\CIMV2\\Security\\MicrosoftTpm',
      'ROOT\\CIMV2\\Security\\MicrosoftVolumeEncryption',
      'ROOT\\CIMV2\\TerminalServices',
      'ROOT\\Cli',
      'ROOT\\dcim',
      'ROOT\\dcim\\sysman',
      'ROOT\\dcim\\sysman\\biosattributes',
      'ROOT\\dcim\\sysman\\wmisecurity',
      'ROOT\\DEFAULT',
      'ROOT\\directory',
      'ROOT\\directory\\LDAP',
      'ROOT\\Hardware',
      'ROOT\\Intel_ME',
      'ROOT\\Interop',
      'ROOT\\Microsoft',
      'ROOT\\Microsoft\\HomeNet',
      'ROOT\\Microsoft\\protectionManagement',
      'ROOT\\Microsoft\\SecurityClient',
      'ROOT\\Microsoft\\Uev',
      'ROOT\\Microsoft\\Windows',
      'ROOT\\Microsoft\\Windows\\AppBackgroundTask',
      'ROOT\\Microsoft\\Windows\\CI',
      'ROOT\\Microsoft\\Windows\\Defender',
      'ROOT\\Microsoft\\Windows\\DeliveryOptimization',
      'ROOT\\Microsoft\\Windows\\DesiredStateConfiguration',
      'ROOT\\Microsoft\\Windows\\DesiredStateConfigurationProxy',
      'ROOT\\Microsoft\\Windows\\DeviceGuard',
      'ROOT\\Microsoft\\Windows\\dfsn',
      'ROOT\\Microsoft\\Windows\\DHCP',
      'ROOT\\Microsoft\\Windows\\Dns',
      'ROOT\\Microsoft\\Windows\\EventTracingManagement',
      'ROOT\\Microsoft\\Windows\\HardwareManagement',
      'ROOT\\Microsoft\\Windows\\Hgs',
      'ROOT\\Microsoft\\Windows\\Powershellv3',
      'ROOT\\Microsoft\\Windows\\PS_MMAgent',
      'ROOT\\Microsoft\\Windows\\RemoteAccess',
      'ROOT\\Microsoft\\Windows\\RemoteAccess\\Client',
      'ROOT\\Microsoft\\Windows\\SMB',
      'ROOT\\Microsoft\\Windows\\SmbWitness',
      'ROOT\\Microsoft\\Windows\\Storage',
      'ROOT\\Microsoft\\Windows\\Storage\\Providers_v2',
      'ROOT\\Microsoft\\Windows\\Storage\\PT',
      'ROOT\\Microsoft\\Windows\\Storage\\PT\\Alt',
      'ROOT\\Microsoft\\Windows\\StorageReplica',
      'ROOT\\Microsoft\\Windows\\TaskScheduler',
      'ROOT\\Microsoft\\Windows\\Wdac',
      'ROOT\\Microsoft\\Windows\\WindowsUpdate',
      'ROOT\\Microsoft\\Windows\\winrm',
      'ROOT\\MSAPPS10',
      'ROOT\\msdtc',
      'ROOT\\MSPS',
      'ROOT\\nap',
      'ROOT\\NetFrameworkv1',
      'ROOT\\PEH',
      'ROOT\\Policy',
      'ROOT\\RSOP',
      'ROOT\\RSOP\\Computer',
      'ROOT\\RSOP\\User',
      'ROOT\\SECURITY',
      'ROOT\\SecurityCenter',
      'ROOT\\SecurityCenter2',
      'ROOT\\ServiceModel',
      'ROOT\\StandardCimv2',
      'ROOT\\StandardCimv2\\embedded',
      'ROOT\\subscription',
      'ROOT\\WMI']

  def __init__(self, debug=False, file_system_helper=None, output_writer=None):
    """Initializes a CIM repository.

    Args:
      debug (Optional[bool]): True if debug information should be written.
      file_system_helper (Optional[FileSystemHelper]): file system helper.
      output_writer (Optional[OutputWriter]): output writer.
    """
    if not file_system_helper:
      file_system_helper = file_system.NativeFileSystemHelper()

    super(CIMRepository, self).__init__()
    self._debug = debug
    self._class_definitions_by_hash = {}
    self._class_value_data_map_by_hash = {}
    self._file_system_helper = file_system_helper
    self._index_binary_tree_file = None
    self._index_mapping_table = None
    self._index_root_page = None
    self._namespace_instances = []
    self._objects_data_file = None
    self._objects_mapping_table = None
    self._output_writer = output_writer
    self._repository_file = None

    self.format_version = None

  def _DebugPrintText(self, text):
    """Prints text for debugging.

    Args:
      text (str): text.
    """
    pass

  def _FormatFilenameAsGlob(self, filename):
    """Formats the filename as a case-insensitive glob.

    Args:
      filename (str): name of the file.

    Returns:
      str: case-insensitive glob of representation the filename.
    """
    pass

  def _GetActiveMappingFile(self, path):
    """Retrieves the active mapping file.

    Args:
      path (str): path to the CIM repository.

    Returns:
      MappingFile: mapping file or None if not available.

    Raises:
      ParseError: if the mapping version file cannot be read.
    """
    pass

  def _GetClassDefinitionByName(self, class_name):
    """Retrieves a class definition by name.

    Args:
      class_name (str): name of the class definition.

    Returns:
      ClassDefinition: class definitions or None.
    """
    pass

  def _GetClassDefinitionByHash(self, class_name_hash):
    """Retrieves a class definition by hash of the name.

    Args:
      class_name_hash (str): hash of the class name.

    Returns:
      ClassDefinition: class definitions or None.
    """
    pass

  def _GetClassValueMapByHash(self, class_name_hash):
    """Retrieves a class value map by hash of the name.

    Args:
      class_name_hash (str): hash of the class name.

    Returns:
      ClassValueMap: class value map or None.

    Raises:
      RuntimeError: if a class definition cannot be found.
    """
    pass

  def _GetHashFromString(self, string):
    """Retrieves the hash of a string.

    Args:
      string (str): string to hash.

    Returns:
      str: hash of the string.
    """
    pass

  def _GetIndexPageByMappedPageNumber(self, mapped_page_number):
    """Retrieves a specific index page by mapped page number.

    Args:
      mapped_page_number (int): mapped page number.

    Returns:
      IndexBinaryTreePage: an index binary-tree page or None.
    """
    pass

  def _GetIndexFirstMappedPage(self):
    """Retrieves the index first mapped page.

    Returns:
      IndexBinaryTreePage: an index binary-tree page or None.

    Raises:
      RuntimeError: if the index first mapped page could not be determined.
    """
    pass

  def _GetIndexRootPage(self):
    """Retrieves the index root page.

    Returns:
      IndexBinaryTreePage: an index binary-tree page or None.
    """
    pass

  def _GetKeysFromIndexPage(self, index_page):
    """Retrieves the keys from an index page.

    Yields:
      str: a CIM key.
    """
    pass

  def _GetObjectsPageByMappedPageNumber(self, mapped_page_number, is_data_page):
    """Retrieves a specific objects page by mapped page number.

    Args:
      mapped_page_number (int): mapped page number.
      is_data_page (bool): True if the page is a data page.

    Returns:
      ObjectsDataPage: objects data page or None.
    """
    pass

  def _GetObjectRecord(
      self, data_type, mapped_page_number, record_identifier, data_size):
    """Retrieves a specific object record.

    Args:
      data_type (str): key data type.
      mapped_page_number (int): mapped page number.
      record_identifier (int): record identifier.
      data_size (int): data size.

    Returns:
      ObjectRecord: an object record or None.

    Raises:
      ParseError: if the objects records could not be parsed.
      RuntimeError: if the objects data file was not opened.
    """
    pass

  def _GetObjectRecordValuesFromKey(self, key_segment):
    """Retrieves the object record values from a key segment.

    Args:
      key_segment (str): an index key segment.

    Returns:
      tuple[str, str, int, int, int]: data type, name hash, page number, record
          identifier and record data size of an object record or None.
    """
    pass

  def _OpenIndexBinaryTreeFile(self, path):
    """Opens an index binary tree.

    Args:
      path (str): path to the CIM repository.

    Returns:
      IndexBinaryTreeFile: index binary tree file or None if not available.
    """
    pass

  def _OpenMappingFile(self, path, filename):
    """Opens a mapping file.

    Args:
      path (str): path to the CIM repository.
      filename (str): mapping file name.

    Returns:
      MappingFile: mapping file or None if not available.
    """
    pass

  def _OpenMappingVersionFile(self, path):
    """Opens a mapping version file.

    Args:
      path (str): path to the CIM repository.

    Returns:
      file: file-like object or None if not available.
    """
    pass

  def _OpenObjectsDataFile(self, path):
    """Opens an objects data file.

    Args:
      path (str): path to the CIM repository.

    Returns:
      ObjectsDataFile: objects data file or None if not available.
    """
    pass

  def _OpenRepositoryFile(self, path):
    """Opens a repository file.

    Args:
      path (str): path to the CIM repository.

    Returns:
      RepositoryFile: repository file or None if not available.
    """
    pass

  def _ReadClassDefinitionObjectRecords(self):
    """Reads class definition object records.

    Yields:
      tuple[str, ObjectRecord]: name hash and class definition object record.
    """
    pass

  def _ReadClassDefinitionsFromObjectRecords(self):
    """Reads the class definitions from object records."""
    pass

  def _ReadInstance(self, instance_reference):
    """Reads an instance.

    Args:
      instance_reference (InstanceReference): instance reference.

    Returns:
      Instance: instance.
    """
    pass

  # TODO: remove after refactor
  def _ReadInstanceFromObjectRecord(self, object_record):
    """Reads an instance.

    Args:
      object_record (ObjectRecord): object record.

    Returns:
      Instance: instance or None.
    """
    pass

  def _ReadInstanceObjectRecords(self):
    """Reads instance object records.

    Yields:
      tuple[str, ObjectRecord]: name hash and instance object record.
    """
    pass

  def _ReadNamespacesFromObjectRecords(self):
    """Reads namespaces from object records."""
    pass

  def Close(self):
    """Closes the CIM repository."""
    pass

  def GetInstances(self):
    """Retrieves instances.

    Yields:
      Instance: an instance.
    """
    pass

  def GetNamespaces(self):
    """Retrieves namespaces.

    Yields:
      Instance: an instance.
    """
    pass

  def GetIndexKeys(self):
    """Retrieves the index keys.

    Yields:
      str: an index key path.
    """
    pass

  # TODO: remove after debugging.
  def GetObjectRecordByKey(self, key):
    """Retrieves a specific object record.

    Args:
      key (str): a CIM key.

    Returns:
      ObjectRecord: an object record or None.
    """
    pass

  def Open(self, path):
    """Opens the CIM repository.

    Args:
      path (str): path to the CIM repository or an individual file.
    """
    pass
