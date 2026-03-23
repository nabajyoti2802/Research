from astropy.io import fits

hdul = fits.open("your_file.fits")
hdul.info()