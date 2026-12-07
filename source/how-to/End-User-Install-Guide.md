(end-user-install-guide)=
# How to Install CADCAST Plugin - Guide

1. First download the correct Cura version 5.11.0 here at this link
https://github.com/Ultimaker/Cura/releases#release-5.11.0
To do this open the link, go down to '**Assets**', its small and after all the text about that update, and you should see 'UltiMaker-Cura-5.11.0-win64-X64.msi'. Download that file.

Because its a '.msi' file It may prompt you "Are you sure you want to Download a potentially dangerous file." and you will press 'Continue to install'. This warning is provided for *every* '.msi' File, downloaded everywhere because it's use to download more files. But because we're downloading from the official Cura GitHub, there's nothing to worry about.

2. Open the 'UltiMaker-Cura-5.11.0-win64-X64.msi' file 
3. When asked for the installation type press on 'typical'.
![[Pasted image 20261119161320.png|380]]
4. After finishing installation. Press the windows key to prompt a application search and search 'Cura', then launch the program
5. While installing you'll ask you to add a printer. Press on 'non-ultimaker printer.' -> Add a non-networked printer. -> 'Custom' -> 'Custom FFF Printer' -> 'Next'. Then change the printer X to be 1000mm. Then change the printer Y to be 1000mm. Then do the same for the printer Z. This will help you put any size part into Cura. 
6. Continue through until you see this screenshot.
![img|500](DefaultCura.png)

7. Find your installation of CADCAST. This folder should contain all of the source code for the plugin. You might have been given a zip folder from someone, or someone might have told you to clone a github repository. Either way, find / get that CADCAST folder accessible to you. 
8. Make sure that the downloaded folder is **unzipped** 
9. Make sure that the downloaded folder name **is** 'CADCAST' 

10. To add the CADCAST plugin to Cura, go to 'Help' -> 'Show Configuration Folder'. It should open your File Explorer. Inside you should see a folder called 'plugins'. Copy the 'CADCAST' downloaded from the previous step into the 'plugins' folder.
![img|500](ShowConfigFolderCura.png)

![[Pasted image 20261119163044.png|497]]

9. Restart Cura
10. After launching Cura again, click on 'Extensions' and you should see 'CADCAST' in the drop down options
![img|500](CostEstimatorInstalled.png)

Feel free to head on over to the [end user documentation](#end-user-usage-docs) to learn how to use the plugin!
