# Bike_Wheel

The goal of this project is to determine **the main harmonics** around which my bike wheel is warped. 
In other words, does my bike wheel look like an inclined plane, or a folded sheet of paper, or some kind of three-folded plane ?

## Method
Use a **caliper** to obtain the lateral deflexion of my wheel at every point on the rim of my wheel.


<img src="Wheel_Image.jpg" alt="drawing" width="400"/>


Then, run the FFT on the data to find the main harmonics. Results here:

## Results
<img src="Résultats.png" alt="drawing" width="800"/>

Therefore, my bike wheel is deformed in a kind of horse saddle way : 

<img src="Horse_Saddle.jpg" alt="drawing" width="600"/>

## Dependencies
```txt
python -m pip install pandas numpy matplotlib scipy
```