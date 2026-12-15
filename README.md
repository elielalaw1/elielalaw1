<a href="https://elielalaw1.github.io/">
  <img src="./media/eli-profile.webp" alt="Eli El-Alawi · Interaction Design and Software Development" width="100%">
</a>

[**Portfolio**](https://elielalaw1.github.io/) · [Portfolio PDF](https://elielalaw1.github.io/downloads/Eli-El-Alawi-Portfolio.pdf) · [CV](https://elielalaw1.github.io/downloads/Eli-El-Alawi-CV.pdf) · [LinkedIn](https://www.linkedin.com/in/eli-el-alawi/)

I'm an Interaction Design master's student at Malmö University and Founding Engineer & UX Lead at LikeLab. I'm drawn to wearables and sports tech. I like building the whole interaction, from what someone sees and does to the code, data and hardware that make it work.

## Project Arcade

<a href="https://elielalaw1.github.io/elielalaw1/">
  <img src="./media/arcade-cover.webp" width="100%" alt="Play Project Arcade. Five checkpoints on a pixel map drawn from Eli’s 2026 GitHub activity.">
</a>

[**Press start**](https://elielalaw1.github.io/elielalaw1/) · Move between five checkpoints with the arrow keys or tap one to open its project.

## Selected projects

### ORBI’s Playground · A character steered by hand

<a href="https://elielalaw1.github.io/orbi.html#case-preview">
  <picture>
    <source media="(prefers-reduced-motion: reduce)" srcset="./media/orbi-still.webp">
    <img src="./media/orbi-live.webp" alt="Live Wisdome Malmö footage showing ORBI’s face moving across the dome above the audience" width="100%">
  </picture>
</a>

At Wisdome Malmö, we used hand gestures to move ORBI across the dome, change his expression and trigger scenes. I co-created the project and worked on the visual direction, gesture mapping and WebGL implementation.

<details>
<summary>How the gesture controls work</summary>

MediaPipe reads the camera feed. Pointing moves ORBI. Holding a pose briefly triggers a scene and releasing it lets the same pose trigger again. A separate WebGL window renders the fisheye view for the dome. Manual controls were available during the performance.

</details>

[**Watch the live demo**](https://elielalaw1.github.io/orbi.html#case-preview) · [TypeScript source](https://github.com/elielalaw1/orbi)

### APEX / VIP · From sensor to CSV

<a href="https://elielalaw1.github.io/apex.html">
  <img src="./media/apex.webp" width="100%" alt="APEX mobile setup and session dashboard, with separate synthetic data captures">
</a>

I built mobile recording for the Polar H10 and a web dashboard for reviewing signals and exporting raw CSVs. I continue to work with Malmö University researchers on pilot collection and data exports through Vertically Integrated Projects (VIP).

<details>
<summary>How recordings are saved and reviewed</summary>

The React Native app writes to SQLite before syncing. If a batch fails to transfer, it stays queued for retry. The dashboard leaves gaps visible in the chart and exports the original samples. The mobile and dashboard images show separate demo runs with synthetic data.

</details>

[**Read the case**](https://elielalaw1.github.io/apex.html) · [TypeScript source](https://github.com/elielalaw1/apexv2)

### Sleeve · A wearable that remembers what you find

<a href="https://elielalaw1.github.io/sleeve.html">
  <img src="./media/sleeve.webp" width="100%" alt="Assembled Sleeve prototype with labelled phone and Watch positions, alongside the actual discovery logbook">
</a>

I built the enclosure, integrated the Arduino UNO Q, camera and Modulinos, and wrote the OpenCV recognition and SwiftUI interfaces for iPhone and Apple Watch. Sleeve was one of the winning projects in the Stranded! challenge during Arduino Week at Malmö University.

<details>
<summary>How an object becomes a logbook entry</summary>

A physical button triggers the camera scan. You can name an unfamiliar object in the phone app and save its image as a reference. A later scan checks your saved references first and lets you add the recognised object to Logbook.

</details>

[**See the wearable and logbook**](https://elielalaw1.github.io/sleeve.html)

### Mobile apps · LikeLab and FitBud

<img src="./media/mobile.webp" width="100%" alt="LikeLab App Store screenshots show brand campaigns and a campaign brief. FitBud screenshots show the daily overview and a coach reply using fictional demo data.">

**LikeLab** is a creator app released on the App Store. I built the React Native app, Supabase backend and brand dashboard, and led UX and App Store submission. Creators can apply for campaigns, submit videos and respond to feedback on each video. [**See the creator workflow**](https://elielalaw1.github.io/likelab.html)

**FitBud** is a working mobile prototype I designed and built. It brings workouts, meals and check-ins together. The strength view compares sets at similar rep counts, and the coach uses selected diary summaries to answer questions. [**See the trends and coach**](https://elielalaw1.github.io/fitbud.html)

## Get in touch

I'm open to 15-credit master's thesis collaborations in spring 2027, especially around wearable interfaces, sports tech and software for making sense of sensor data.

[Email](mailto:elielalawi03@gmail.com) · [LinkedIn](https://www.linkedin.com/in/eli-el-alawi/)
