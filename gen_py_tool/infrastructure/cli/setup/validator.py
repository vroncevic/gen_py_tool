# -*- coding: UTF-8 -*-

'''
Module
    validator.py
Copyright
    Copyright (C) 2021 - 2027 Vladimir Roncevic <elektron.ronca@gmail.com>
    gen_py_tool is free software: you can redistribute it and/or modify it
    under the terms of the GNU General Public License as published by the
    Free Software Foundation, either version 3 of the License, or
    (at your option) any later version.
    gen_py_tool is distributed in the hope that it will be useful, but
    WITHOUT ANY WARRANTY; without even the implied warranty of
    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.
    See the GNU General Public License for more details.
    You should have received a copy of the GNU General Public License along
    with this program. If not, see <http://www.gnu.org/licenses/>.
Info
    Validator for CLIBundle instances.
'''

from __future__ import annotations

from collections.abc import Sequence

from ats_utilities.exceptions.ats_type_error import ATSTypeError
from ats_utilities.exceptions.ats_value_error import ATSValueError
from ats_utilities.option.imanager import IOptionManager
from ats_utilities.validation.check_type import istype
from ats_utilities.validation.check_value import not_none

from gen_py_tool.core.service.iservice import IService
from gen_py_tool.infrastructure.cli.setup.bundle import CLIBundle

__author__ = 'Vladimir Roncevic'
__copyright__ = 'Copyright (C) 2021 - 2027 Vladimir Roncevic <elektron.ronca@gmail.com>'
__credits__ = ['Vladimir Roncevic', 'Python Software Foundation']
__license__ = 'https://github.com/vroncevic/gen_py_tool/blob/dev/LICENSE'
__version__ = '1.4.3'
__maintainer__ = 'Vladimir Roncevic'
__email__ = 'elektron.ronca@gmail.com'
__status__ = 'Updated'


class CLIBundleValidator:
    '''
        Validator for CLIBundle instances.

        It defines:

            :methods:
                | validate - Validates the CLI bundle.
                | is_valid - Checks if the CLI bundle is valid.
    '''

    @classmethod
    def validate(cls, bundle: CLIBundle) -> None:
        '''
            Validates the CLI bundle.

            :param bundle: CLI bundle to validate.
            :exceptions:
                | ATSValueError: If bundle or any attribute is None.
                | ATSTypeError: If bundle or any attribute has invalid type.
        '''
        ctx: str = 'cli_bundle_validator::validate(...)'
        not_none(bundle, ctx, 'the cli bundle must be provided')
        istype(bundle, CLIBundle, ctx, 'the cli bundle must be an instance of CLIBundle')

        not_none(bundle.service, ctx, 'the service must be provided')
        not_none(bundle.parser, ctx, 'the parser must be provided')
        not_none(bundle.commands, ctx, 'the commands sequence must be provided')

        istype(bundle.service, IService, ctx, 'the service must be an instance of IService')
        istype(bundle.parser, IOptionManager, ctx, 'the parser must be an instance of IOptionManager')
        istype(bundle.commands, Sequence, ctx, 'the commands sequence must be a Sequence')

    @classmethod
    def is_valid(cls, bundle: CLIBundle) -> bool:
        '''
            Checks if the CLI bundle is valid.

            :param bundle: CLI bundle to check.
            :return: True if valid, False otherwise.
            :exceptions: None.
        '''
        try:
            cls.validate(bundle)
            return True
        except (ATSValueError, ATSTypeError):
            return False
