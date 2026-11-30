import csv
import io
import sys
import unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from nal_quality import normalize_use_code,field_state,scan_stream
from nal_sources import REQUIRED_COLUMNS

META={'county_code':'11','assessment_year':2026,'source_version':'TEST'}

def record(**changes):
    row={h:'' for h in REQUIRED_COLUMNS}
    row.update(CO_NO='11',ASMNT_YR='2026',FILE_T='R',RS_ID='TEST',PARCEL_ID='000-001',
        DOR_UC='004',NO_RES_UNTS='1',JV='100000',TOT_LVG_AREA='900',
        ACT_YR_BLT='2000',EFF_YR_BLT='2000',CONST_CLASS='3',
        PHY_ADDR1='100 SYNTHETIC ST',PHY_CITY='SYNTHETIC',PHY_ZIPCD='01234')
    row.update(changes)
    return row

def stream(rows,short=False):
    text=io.StringIO(newline='')
    fields=sorted(REQUIRED_COLUMNS)
    w=csv.DictWriter(text,fieldnames=fields)
    w.writeheader()
    for r in rows:w.writerow(r)
    if short:text.write('11,short\n')
    text.seek(0)
    return text

class QualityTests(unittest.TestCase):
    def test_use_normalization_does_not_accept_float_or_out_of_range(self):
        self.assertEqual(normalize_use_code(' 4 '),'004')
        for value in ['','4.0','100','0004','-4','abc']:
            self.assertIsNone(normalize_use_code(value))

    def test_missing_zero_invalid_are_distinct(self):
        self.assertEqual(field_state('','integer',2026)[0],'missing')
        self.assertEqual(field_state('0','integer',2026)[0],'valid')
        self.assertTrue(field_state('0','integer',2026)[2])
        self.assertEqual(field_state('-1','decimal',2026)[0],'invalid')
        self.assertEqual(field_state('2027','year',2026)[0],'invalid')
        self.assertEqual(field_state('0000','year',2026)[0],'invalid')
        self.assertEqual(field_state('01234','zip',2026)[0],'valid')

    def test_partition_and_common_area_not_added_to_candidates(self):
        rows=[record(),record(PARCEL_ID='2',DOR_UC='5'),record(PARCEL_ID='3',DOR_UC='009'),record(PARCEL_ID='4',DOR_UC='001')]
        c,f,u,_=scan_stream(stream(rows),META)
        self.assertEqual((c['row_count'],c['candidate_row_count'],c['excluded_row_count'],c['quarantined_row_count']),(4,2,2,0))
        self.assertEqual(c['common_area_row_count'],1)
        self.assertEqual(u['005'],1)

    def test_duplicate_keys_flagged_without_silent_deduplication(self):
        c,f,u,_=scan_stream(stream([record(),record(JV='200000')]),META)
        self.assertEqual(c['candidate_row_count'],2)
        self.assertEqual(c['duplicate_key_count'],1)
        self.assertEqual(c['duplicate_extra_row_count'],1)
        jv=next(x for x in f if x['source_use_code']=='004' and x['source_column']=='JV')
        self.assertEqual(jv['valid_value_sum'],'300000')

    def test_bad_metadata_quarantines_each_row_once(self):
        rows=[record(CO_NO='12',ASMNT_YR='2025',FILE_T='F'),record(PARCEL_ID='',RS_ID=''),record(DOR_UC='4.0')]
        c,_,_,_=scan_stream(stream(rows,short=True),META)
        self.assertEqual(c['quarantined_row_count'],4)
        self.assertEqual(c['candidate_row_count'],0)
        self.assertEqual(c['year_mismatch_count'],1)
        self.assertEqual(c['row_width_error_count'],1)

    def test_missing_field_does_not_remove_candidate_and_coverage_reconciles(self):
        c,f,_,_=scan_stream(stream([record(JV=''),record(PARCEL_ID='2',JV='0'),record(PARCEL_ID='3',JV='bad')]),META)
        self.assertEqual(c['candidate_row_count'],3)
        jv=next(x for x in f if x['source_use_code']=='004' and x['source_column']=='JV')
        self.assertEqual([jv[k] for k in ['missing_value_count','valid_value_count','invalid_value_count','zero_value_count']],[1,1,1,1])
        self.assertEqual(jv['valid_value_sum'],'0')
        empty=next(x for x in f if x['source_use_code']=='005' and x['source_column']=='JV')
        self.assertIsNone(empty['valid_value_sum'])

    def test_leading_zero_parcel_ids_remain_distinct(self):
        c,_,_,_=scan_stream(stream([record(PARCEL_ID='0001'),record(PARCEL_ID='1')]),META)
        self.assertEqual(c['duplicate_key_count'],0)

    def test_multiline_quoted_field_is_one_logical_row(self):
        c,_,_,_=scan_stream(stream([record(PHY_ADDR1='100 SYNTHETIC\nSTREET')]),META)
        self.assertEqual(c['row_count'],1)
        self.assertEqual(c['quarantined_row_count'],0)

if __name__=='__main__':unittest.main()
