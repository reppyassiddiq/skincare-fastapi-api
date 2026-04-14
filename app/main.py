from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from app.schemas import ForwardChainingRequest
from app.engine import forward_chaining
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="API Sistem Pakar Skincare", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    errors = []

    for err in exc.errors():
        field = err["loc"][-1]
        message = err["msg"].replace("Value error, ", "")
        errors.append({
            "field": field,
            "message": message
        })

    return JSONResponse(
        status_code=422,
        content={
            "success": False,
            "message": "Validasi gagal.",
            "errors": errors
        }
    )


@app.get("/")
def root():
    return {"message": "API forward chaining berjalan"}


@app.post("/infer")
def inferensi(payload: ForwardChainingRequest):
    result = forward_chaining(
        gejala_kode=payload.gejala_kode,
        kebiasaan_kode=payload.kebiasaan_kode
    )
    return {
        "success": True,
        "message": "Inferensi berhasil.",
        "data": result
    }