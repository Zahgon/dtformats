# -*- coding: utf-8 -*-
"""Windows AMCache (AMCache.hve) files."""

import pyregf

from dtformats import data_format
from dtformats import errors


class WindowsAMCacheFile(data_format.BinaryDataFile):
  """Windows AMCache (AMCache.hve) file."""

  _APPLICATION_KEY_DESCRIPTIONS = {
      'ProgramId': 'Program identifier',
      'ProgramInstanceId': 'Program instance identifier'}

  _APPLICATION_FILE_KEY_DESCRIPTIONS = {}

  _FILE_REFERENCE_KEY_DESCRIPTIONS = {
      '0': 'Product name',
      '1': 'Company name',
      '3': 'Language code',
      '5': 'File version',
      '6': 'File size',
      '7': 'PE/COFF image size',
      '9': 'PE/COFF checksum',
      'c': 'File description',
      'd': 'PE/COFF image version',
      'f': 'PE/COFF compilation time',
      '11': 'File modification time',
      '12': 'File creation time',
      '15': 'Path',
      '100': 'Program identifier',
      '101': 'SHA-1'}

  _PROGRAM_KEY_DESCRIPTIONS = {
      '0': 'Name',
      '1': 'Version',
      '2': 'Publisher',
      '3': 'Language code',
      '6': 'Installation method',
      '7': 'Uninstallation key paths',
      'a': 'Installation time',
      'b': 'Uninstallation time',
      'd': 'Installation directories',
      'Files': 'File reference key identifiers'}

  _ROOT_KEY_NAMES = frozenset([
      '{11517b7c-e79d-4e20-961b-75a811715add}',
      '{356c48f6-2fee-e7ef-2a64-39f59ec3be22}'])

  def _GetValueDataAsObject(self, value):
    """Retrieves the value data as an object.

    Args:
      value (pyregf_value): value.

    Returns:
      object: data as a Python type.

    Raises:
      ParseError: if the value data cannot be read.
    """
    pass

  def _ReadApplicationFileKey(self, application_file_key):
    """Reads an application file key.

    Args:
      application_file_key (pyregf_key): application file key.
    """
    pass

  def _ReadApplicationKey(self, application_key):
    """Reads an application key.

    Args:
      application_key (pyregf_key): application key.
    """
    pass

  def _ReadFileKey(self, file_key):
    """Reads a File key.

    Args:
      file_key (pyregf_key): File key.
    """
    pass

  def _ReadFileReferenceKey(self, file_reference_key):
    """Reads a file reference key.

    Args:
      file_reference_key (pyregf_key): file reference key.
    """
    pass

  def _ReadInventoryApplicationFileKey(self, inventory_application_file_key):
    """Reads a InventoryApplicationFile key.

    Args:
      inventory_application_file_key (pyregf_key): InventoryApplicationFile key.
    """
    pass

  def _ReadInventoryApplicationKey(self, inventory_application_key):
    """Reads a InventoryApplication key.

    Args:
      inventory_application_key (pyregf_key): InventoryApplication key.
    """
    pass

  def _ReadProgramKey(self, program_key):
    """Reads a program key.

    Args:
      program_key (pyregf_key): program key.
    """
    pass

  def _ReadProgramsKey(self, programs_key):
    """Reads a Programs key.

    Args:
      programs_key (pyregf_key): Programs key.
    """
    pass

  def ReadFileObject(self, file_object):
    """Reads a Windows AMCache file-like object.

    Args:
      file_object (file): file-like object.

    Raises:
      ParseError: if the file cannot be read.
    """
    pass
