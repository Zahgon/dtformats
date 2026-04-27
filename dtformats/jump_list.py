# -*- coding: utf-8 -*-
"""Windows Jump List files:
* .automaticDestinations-ms
* .customDestinations-ms
"""

import os

import pylnk
import pyolecf

from dtformats import data_format
from dtformats import data_range
from dtformats import errors


class JumpListEntry(object):
  """Jump list entry.

  Attributes:
    identifier (str): identifier.
    lnk_file (pylnk.file): LNK file.
  """

  def __init__(self, identifier):
    """Initializes the jump list entry.

    Args:
      identifier (str): identifier.
    """
    super(JumpListEntry, self).__init__()
    self.identifier = identifier
    self.lnk_file = None

  def __del__(self):
    """Destroys the jump list entry."""
    if self.lnk_file:
      self.lnk_file.close()
      self.lnk_file = None

  def ReadFileObject(self, file_object):
    """Reads the LNK file from a file-like object.

    Args:
      file_object (file): file-like object that contains the LNK file
          entry data.
    """
    pass


class AutomaticDestinationsFile(data_format.BinaryDataFile):
  """Automatic Destinations Jump List (.automaticDestinations-ms) file."""

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric and dtFormats definition files.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile('jump_list.yaml')

  # TODO: add custom formatter for pin status.
  _DEBUG_INFORMATION = data_format.BinaryDataFile.ReadDebugInformationFile(
      'jump_list.debug.yaml', custom_format_callbacks={
          'filetime': '_FormatIntegerAsFiletime',
          'path_size': '_FormatIntegerAsPathSize'})

  def __init__(self, debug=False, file_system_helper=None, output_writer=None):
    """Initializes an Automatic Destinations Jump List file.

    Args:
      debug (Optional[bool]): True if debug information should be written.
      file_system_helper (Optional[FileSystemHelper]): file system helper.
      output_writer (Optional[OutputWriter]): output writer.
    """
    super(AutomaticDestinationsFile, self).__init__(
        debug=debug, file_system_helper=file_system_helper,
        output_writer=output_writer)
    self._format_version = None
    self._olecf_file = None

  def _FormatIntegerAsPathSize(self, integer):
    """Formats an integer as a path size.

    Args:
      integer (int): integer.

    Returns:
      str: integer formatted as path size.
    """
    pass

  def _ReadDestList(self, root_item):
    """Reads the DestList stream.

    Args:
      root_item (pyolecf.item): OLECF root item.

    Raises:
      ParseError: if the root item or DestList stream is missing.
    """
    pass

  def _ReadDestListEntry(self, olecf_item, stream_offset):
    """Reads a DestList stream entry.

    Args:
      olecf_item (pyolecf.item): OLECF item.
      stream_offset (int): stream offset of the entry.

    Returns:
      int: entry data size.

    Raises:
      ParseError: if the DestList stream entry cannot be read.
    """
    pass

  def _ReadDestListHeader(self, olecf_item):
    """Reads the DestList stream header.

    Args:
      olecf_item (pyolecf.item): OLECF item.

    Raises:
      ParseError: if the DestList stream header cannot be read.
    """
    pass

  def _ReadJumpListEntry(self, olecf_item):
    """Reads a jump list entry.

    Args:
      olecf_item (pyolecf.item): OLECF item.

    Returns:
      JumpListEntry: a jump list entry.

    Raises:
      ParseError: if the jump list entry cannot be read.
    """
    pass

  def Close(self):
    """Closes an Automatic Destinations Jump List file.

    Raises:
      IOError: if the file is not opened.
      OSError: if the file is not opened.
    """
    pass

  def GetJumpListEntries(self):
    """Retrieves jump list entries.

    Yields:
      JumpListEntry: a jump list entry.
    """
    pass

  def ReadFileObject(self, file_object):
    """Reads an Automatic Destinations Jump List file-like object.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the file cannot be read.
    """
    pass


class CustomDestinationsFile(data_format.BinaryDataFile):
  """Custom Destinations Jump List (.customDestinations-ms) file."""

  # Using a class constant significantly speeds up the time required to load
  # the dtFabric and dtFormats definition files.
  _FABRIC = data_format.BinaryDataFile.ReadDefinitionFile('jump_list.yaml')

  _DEBUG_INFORMATION = data_format.BinaryDataFile.ReadDebugInformationFile(
      'jump_list.debug.yaml', custom_format_callbacks={
          'category_type': '_FormatIntegerAsCategoryType'})

  # TODO: add callback for known category identifier.

  _CATEGORY_FOOTER_SIGNATURE = b'\xab\xfb\xbf\xba'

  _CATEGORY_TYPES = {
      0: 'Custom category',
      1: 'Known category',
      2: 'User tasks'}

  _LNK_GUID = (
      b'\x01\x14\x02\x00\x00\x00\x00\x00\xc0\x00\x00\x00\x00\x00\x00\x46')

  def __init__(self, debug=False, file_system_helper=None, output_writer=None):
    """Initializes a Custom Destinations Jump List file.

    Args:
      debug (Optional[bool]): True if debug information should be written.
      file_system_helper (Optional[FileSystemHelper]): file system helper.
      output_writer (Optional[OutputWriter]): output writer.
    """
    super(CustomDestinationsFile, self).__init__(
        debug=debug, file_system_helper=file_system_helper,
        output_writer=output_writer)
    self._entries = []

  def _FormatIntegerAsCategoryType(self, integer):
    """Formats an integer as a category type.

    Args:
      integer (int): integer.

    Returns:
      str: integer formatted as a category type .
    """
    pass

  def _ReadCategoryFooter(self, file_object):
    """Reads the category footer.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the category footer cannot be read.
    """
    pass

  def _ReadCategoryHeader(self, file_object, file_offset):
    """Reads a category header.

    Args:
      file_object (file): file-like object.
      file_offset (int): offset of the category header relative to the start of
          the file.

    Returns:
      tuple[custom_category_header, int]: category header and the number of
          bytes read.

    Raises:
      ParseError: if the category header cannot be read.
    """
    pass

  def _ReadFileHeader(self, file_object):
    """Reads the file header.

    Args:
      file_object (file): file-like object.

    Returns:
      tuple[custom_file_header, int]: file header and the number of bytes read.

    Raises:
      ParseError: if the file header cannot be read.
    """
    pass

  def _ReadJumpListEntry(self, file_object):
    """Reads a jump list entry.

    Args:
      file_object (file): file-like object.

    Returns:
      JumpListEntry: a jump list entry.

    Raises:
      ParseError: if the jump list entry cannot be read.
    """
    pass

  def GetJumpListEntries(self):
    """Retrieves jump list entries.

    Yields:
      JumpListEntry: a jump list entry.

    Raises:
      ParseError: if the jump list entries cannot be read.
    """
    pass

  def ReadFileObject(self, file_object):
    """Reads a Custom Destinations Jump List file-like object.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the file cannot be read.
    """
    pass
