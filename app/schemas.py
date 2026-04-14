from typing import List
from pydantic import BaseModel, field_validator


class ForwardChainingRequest(BaseModel):
    gejala_kode: List[str]
    kebiasaan_kode: List[str]

    @field_validator("gejala_kode")
    @classmethod
    def validate_gejala(cls, value: List[str]):
        if len(value) < 3:
            raise ValueError("Pilih minimal 3 gejala sebelum melanjutkan.")
        if len(value) > 5:
            raise ValueError("Maksimal gejala yang dapat dipilih adalah 5.")
        return value

    @field_validator("kebiasaan_kode")
    @classmethod
    def validate_kebiasaan(cls, value: List[str]):
        if len(value) == 0:
            return value  

        if len(value) < 3:
            raise ValueError("Pilih minimal 3 kebiasaan atau kosongkan saja.")
        if len(value) > 5:
            raise ValueError("Maksimal kebiasaan yang dapat dipilih adalah 5.")
        return value