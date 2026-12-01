"""Synthetic boundary cases for evidence selection and acquisition validation."""
import csv
import io
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'scripts'))
from nal_sources import classify_files, validate_archive, REQUIRED_COLUMNS, NAL_ROOT

class SourceSelectionTests(unittest.TestCase):
    def file(self,name):
        return {'Name':name,'ServerRelativeUrl':NAL_ROOT+'/2026F/'+name}

    def test_preliminary_or_other_year_cannot_fill_final_gap(self):
        files=[self.file('DeSoto 24 Preliminary NAL 2026.zip'),self.file('DeSoto 24 Final NAL 2025.zip')]
        grouped,rejected=classify_files(files,{'24':'DeSoto'},2026)
        self.assertEqual(grouped['24'],[])
        self.assertEqual(len(rejected),2)

    def test_duplicate_candidates_remain_ambiguous(self):
        file=self.file('Alachua 11 Final NAL 2026.zip')
        grouped,_=classify_files([file,file],{'11':'Alachua'},2026)
        self.assertEqual(len(grouped['11']),2)

    def test_county_code_name_mismatch_rejected(self):
        grouped,rejected=classify_files([self.file('Baker 11 Final NAL 2026.zip')],{'11':'Alachua'},2026)
        self.assertFalse(grouped['11'])
        self.assertEqual(len(rejected),1)

    def test_dade_alias_supported_without_changing_canonical_name(self):
        grouped,rejected=classify_files([self.file('Dade 23 Final NAL 2026.zip')],{'23':'Miami-Dade'},2026)
        self.assertEqual(len(grouped['23']),1)
        self.assertFalse(rejected)

    def test_wrong_folder_and_hidden_files_not_selected(self):
        file=self.file('Alachua 11 Final NAL 2026.zip')
        file['ServerRelativeUrl']=file['ServerRelativeUrl'].replace('/2026F/','/2026P/')
        grouped,rejected=classify_files([file,self.file('~Alachua 11 Final NAL 2026.zip')],{'11':'Alachua'},2026)
        self.assertFalse(grouped['11'])
        self.assertEqual(len(rejected),1)

class ArchiveTests(unittest.TestCase):
    def make_archive(self,folder,year='2026',file_type='R',county='11',missing=None):
        headers=sorted(REQUIRED_COLUMNS-({missing} if missing else set()))
        source=io.StringIO(newline='')
        writer=csv.DictWriter(source,fieldnames=headers)
        writer.writeheader()
        row={h:'' for h in headers}
        row.update({k:v for k,v in {'CO_NO':county,'ASMNT_YR':year,'FILE_T':file_type,'PARCEL_ID':'000-001','RS_ID':'TEST'}.items() if k in headers})
        writer.writerow(row)
        path=Path(folder)/'synthetic.zip'
        with zipfile.ZipFile(path,'w',zipfile.ZIP_DEFLATED) as z: z.writestr('synthetic.csv',source.getvalue())
        meta={'source_file_bytes':path.stat().st_size,'county_code':'11','assessment_year':2026}
        return path,meta

    def test_valid_archive_retains_submission_and_validation_limits(self):
        with tempfile.TemporaryDirectory() as folder:
            path,meta=self.make_archive(folder)
            version,summary=validate_archive(path,meta)
            self.assertEqual(version,'TEST')
            self.assertIn('All-row validation',summary)

    def test_wrong_year_county_and_roll_type_rejected(self):
        for kwargs in [{'year':'2025'},{'county':'12'},{'file_type':'F'}]:
            with self.subTest(kwargs=kwargs),tempfile.TemporaryDirectory() as folder:
                path,meta=self.make_archive(folder,**kwargs)
                with self.assertRaises(ValueError): validate_archive(path,meta)

    def test_missing_column_and_transfer_size_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            path,meta=self.make_archive(folder,missing='NO_RES_UNTS')
            with self.assertRaises(ValueError): validate_archive(path,meta)
            path,meta=self.make_archive(folder)
            meta['source_file_bytes']+=1
            with self.assertRaises(ValueError): validate_archive(path,meta)

if __name__=='__main__': unittest.main()
