from pyspark.sql.functions import udf
from pyspark.sql.types import FloatType

@udf(returnType=FloatType())
def inr_to_usd(inr):
    """ convert inr to usd (1 usd = 88.72 rs). """
    return inr / 88.72
