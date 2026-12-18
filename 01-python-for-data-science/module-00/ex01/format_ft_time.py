import time
from datetime import datetime

epoch_label = "January 1, 1970"
seconds = time.time()
out_time = (f"Seconds since {epoch_label}: {seconds:,.4f} "
            f"or {seconds:.2e} in scientific notation")
print(out_time)

print(datetime.now().strftime("%b %d %Y"))
