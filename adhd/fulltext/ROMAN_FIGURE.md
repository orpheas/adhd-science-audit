# Where are the reported peaks in Figure 1?

**The published peak coordinates appear to miss the blue overlays on the two slices that should contain them.** This is a second reason to verify [Roman-Urrestarazu et al.’s structural MRI results](https://pmc.ncbi.nlm.nih.gov/articles/PMC4854937/#Fig1), alongside the [three-atlas comparison](ROMAN_ATLAS.md). The figure and text could differ because of a coordinate, caption, alignment or display issue. Resolving this requires the original statistical maps and their spatial transforms.

| Reported peak (MNI mm) | Captioned slice containing the peak | Estimated distance to nearest blue pixel |
|---|---|---:|
| Left (−18, −40, 22) | Panel b at z = 22 | 13.9–16.0 mm |
| Right (16, −32, 42) | Panel c at x = 16 | 24.1–25.6 mm |

For example, the right peak is reported at z = 42. The upper edge of the visible blue region in panel c was around z = 25–26 in our fits. Panel a at y = −10 contains neither reported peak by definition. The figure contains slices through clusters, so we did not assume the centers of the blue areas were peaks.

## How we estimated the distances

We used the caption’s orientation and slice coordinates. For each panel we aligned the grayscale anatomy to the corresponding MNI152 nonlinear asymmetric template slice bundled with NiMARE 0.22.1. We fitted in-plane translation, horizontal and vertical scale, brightness and contrast by least squares. We excluded blue-dominant pixels and the panel letters from fitting. The background correlation was about .90–.98 in b and .88–.96 in c. Correlation measures overall agreement and cannot guarantee local accuracy.

For each peak, we took the minimum in-plane distance to a visible blue pixel on its side. We repeated this with two encodings of the same figure, 1 and 2 mm template resolutions, and blue intensity exceeding both red and green by more than 30, 50 or 70 on a 0–255 scale. The ranges cover these 12 settings per peak. They are sensitivity ranges, not confidence intervals. JPEG compression, the unknown display template and cropping limit precision. We did not examine the underlying scans or find evidence of manipulation.

## Reproduce

Save the [PMC image](https://pmc-oa-opendata.s3.amazonaws.com/PMC4854937.1/787_2015_755_Fig1_HTML.jpg) as `roman.jpg` and the [publisher image](https://media.springernature.com/full/springer-static/image/art%3A10.1007%2Fs00787-015-0755-8/MediaObjects/787_2015_755_Fig1_HTML.jpg) as `roman2.jpg`. Run `python roman_figure.py /path/to/folder` in the NiMARE environment with Pillow. [Code](roman_figure.py) · [Fits and distances](roman_figure.csv) · [Downstream uses](ROMAN_REVIEWS.md)
