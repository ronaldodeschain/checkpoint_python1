from pydantic import BaseModel, validator

class serie(BaseModel):
    titulo: str 
    genero: str 
    ano_lancamento: int
    temporadas: int
    
    @validator('ano_lancamento')
    def validar_ano_lancamento(cls, v):
        if v < 1900:
            raise ValueError('O ano de lançamento deve ser maior que 1900')
        return v
    
    @validator('temporadas')
    def validar_temporadas(cls, v):
        if v < 1:
            raise ValueError('A série tem que ter no mínimo 1 temporada')
        return v