from odoo.tests.common import TransactionCase # type: ignore
from odoo import fields # type: ignore
import logging

class TestProperty(TransactionCase):

    def setUp(self,*args,**kwargs):
        super(TestProperty,self).setUp()
        _logger = logging.getLogger(__name__)

        _logger.info("###########################################################TEST STARTED***************************************************************************")

        self.property_01_record = self.env['property'].create({
                'ref':'Prt1000',
                'name':'property 1000',
                'description':'property 100 desc',
                'postcode':'100064',
                'date_availability': fields.Date.today(),
                'bedrooms':4,
                'expected_price':200000,
                'selling_price':3000000,
        })

    def test_01_property_values(self):
        property_id = self.property_01_record

        self.assertRecordValues(property_id,[{
                'ref':'Prt1000',
                'name':'property 1000',
                'description':'property 100 desc',
                'postcode':'100064',
                'date_availability': fields.Date.today(),
                'bedrooms':4,
                'expected_price':200000,
                'selling_price':3000000,            
        }])