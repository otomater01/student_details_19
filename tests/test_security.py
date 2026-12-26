from odoo.exceptions import AccessError
from odoo.tests import TransactionCase, new_test_user, tagged


@tagged('post_install', '-at_install')
class TestSecurity(TransactionCase):

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        G = 'base.group_user,student_details_19.group_'
        cls.officer = new_test_user(cls.env, 'sec_ao1', groups=G + 'admission_officer')
        cls.other = new_test_user(cls.env, 'sec_ao2', groups=G + 'admission_officer')
        cls.manager = new_test_user(cls.env, 'sec_mgr', groups=G + 'student_manager')
        cls.portal = new_test_user(cls.env, 'sec_portal', groups='base.group_portal')
        cls.batch = cls.env['student.batch'].create({'name': 'Sec-Batch'})
        cls.student = cls.env['student.details'].create({
            'name': 'Sec One', 'branch': 'kochi', 'phone': '9000000001',
            'batch_id': cls.batch.id, 'admission_officer_id': cls.officer.id})
        cls.enrollment = cls.env['student.enrollment'].create({
            'student_id': cls.student.id, 'batch_id': cls.batch.id, 'total_fee': 1000})
        cls.payment = cls.env['student.fee.payment'].create({
            'enrollment_id': cls.enrollment.id, 'amount': 500, 'payment_source': 'razorpay'})

    def test_payments_follow_student_visibility(self):
        domain = [('id', '=', self.payment.id)]
        Payment = self.env['student.fee.payment']
        self.assertTrue(Payment.with_user(self.officer).search(domain))
        self.assertTrue(Payment.with_user(self.manager).search(domain))
        self.assertFalse(Payment.with_user(self.other).search(domain))

    def test_only_manager_confirms_payment(self):
        payment = self.payment.with_user(self.officer)
        with self.assertRaises(AccessError):
            payment.action_mark_paid_manually()
        with self.assertRaises(AccessError):
            payment.write({'amount_received': 500})
        self.payment.with_user(self.manager).action_mark_paid_manually()
        self.assertEqual(self.payment.razorpay_status, 'paid')

    def test_dashboard_blocked(self):
        for user in (self.portal, self.officer):
            with self.assertRaises(AccessError):
                self.env['student.batch'].with_user(user).get_saas_dashboard()
        self.assertTrue(self.env['student.batch'].with_user(self.manager).get_saas_dashboard())

    def test_accounts_random_password_and_rights(self):
        with self.assertRaises(AccessError):
            self.student.with_user(self.officer).action_sync_moodle_and_portal()
        result = self.student.with_user(self.manager).action_sync_moodle_and_portal()
        first = result['temp_password']
        self.assertGreaterEqual(len(first), 12)
        reset = self.student.with_user(self.manager).action_reset_portal_password()
        self.assertNotEqual(first, reset['temp_password'])
