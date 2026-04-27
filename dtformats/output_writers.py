# -*- coding: utf-8 -*-
"""Output writer."""

import abc


class OutputWriter(object):
  """Output writer."""

  @abc.abstractmethod
  def Close(self):
    """Closes the output writer object.

    Raises:
      IOError: if the output writer cannot be closed.
    """

  @abc.abstractmethod
  def Open(self):
    """Opens the output writer object.

    Raises:
      IOError: if the output writer cannot be opened.
    """

  @abc.abstractmethod
  def WriteText(self, text):
    """Writes text to the output.

    Args:
      text (str): text to write.
    """

  @abc.abstractmethod
  def WriteValue(self, description, value):
    """Writes a value.

    Args:
      description (str): description.
      value (str): value to write.
    """


class StdoutWriter(OutputWriter):
  """Stdout output writer."""

  def Close(self):
    """Closes the output writer object."""
    pass

  def Open(self):
    """Opens the output writer object."""
    pass

  def WriteText(self, text):
    """Writes text to the output.

    Args:
      text (str): text to write.
    """
    pass

  def WriteValue(self, description, value):
    """Writes a value.

    Args:
      description (str): description.
      value (object): value.
    """
    pass
