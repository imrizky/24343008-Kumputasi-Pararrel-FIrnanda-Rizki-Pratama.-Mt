{
 "cells": [
  {
   "cell_type": "markdown",
   "id": "298bf96b-cbcf-45d4-8cf3-52dfe4ae0854",
   "metadata": {},
   "source": [
    "## Serial"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "6ac93f8f-df91-416b-a8bd-3bfd16e70781",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "Estimasi π: 3.140656\n",
      "Nilai asli π: 3.141592653589793\n",
      "Error: 0.0009366535897932238\n",
      "Waktu eksekusi: 0.1982 detik\n"
     ]
    }
   ],
   "source": [
    "import random\n",
    "import time\n",
    "import math\n",
    "\n",
    "def calculate_pi_serial(num_samples):\n",
    "    inside_circle = 0\n",
    "    \n",
    "    for _ in range(num_samples):\n",
    "        x = random.uniform(-1, 1)\n",
    "        y = random.uniform(-1, 1)\n",
    "        \n",
    "        # Cek apakah titik berada dalam lingkaran\n",
    "        if x**2 + y**2 <= 1:\n",
    "            inside_circle += 1\n",
    "    \n",
    "    pi_estimate = 4 * inside_circle / num_samples\n",
    "    return pi_estimate\n",
    "\n",
    "# Testing\n",
    "if __name__ == \"__main__\":\n",
    "    num_samples = 1_000_000\n",
    "    \n",
    "    start_time = time.time()\n",
    "    pi_est = calculate_pi_serial(num_samples)\n",
    "    end_time = time.time()\n",
    "    \n",
    "    print(f\"Estimasi π: {pi_est}\")\n",
    "    print(f\"Nilai asli π: {math.pi}\")\n",
    "    print(f\"Error: {abs(pi_est - math.pi)}\")\n",
    "    print(f\"Waktu eksekusi: {end_time - start_time:.4f} detik\")\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "c0511ccd-6237-4184-bf12-23217c1a8015",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.11.15"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
