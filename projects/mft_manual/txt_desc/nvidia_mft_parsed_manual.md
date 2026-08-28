<!-- image -->

NVIDIA Firmware Tools (MFT) Documentation v4.30.0

## Table of contents Table of contents

| Release Notes Release Notes                                                                           |   6 |
|-------------------------------------------------------------------------------------------------------|-----|
| General Information General Information                                                               |   6 |
| Dependencies Dependencies                                                                             |  10 |
| Supported Operating Systems and Platforms Supported Operating Systems and Platforms                   |  11 |
| Supported Flash Types Supported Flash Types                                                           |  18 |
| Supported Interface Cards (NICs) Supported Interface Cards (NICs)                                     |  19 |
| Supported Adapter Cards Firmware Versions Supported Adapter Cards Firmware Versions                   |  20 |
| Supported Switch Systems Software Supported Switch Systems Software                                   |  20 |
| Changes and New Features Changes and New Features                                                     |  21 |
| MFT Bug Fixes in this Version MFT Bug Fixes in this Version                                           |  22 |
| MFT Known Issues MFT Known Issues                                                                     |  23 |
| User Manual User Manual                                                                               |  33 |
| Access to Hardware Devices Access to Hardware Devices                                                 |  34 |
| Compilation and Installation Compilation and Installation                                             |  38 |
| Firmware Generation, Conguration, and Update Tools Firmware Generation, Conguration, and Update Tools |  39 |
| mst Service mst Service                                                                               |  40 |
| Linux Linux                                                                                           |  41 |
| Running mst in an Environment without a Kernel Running mst in an Environment without a Kernel         |  46 |
| Windows Windows                                                                                       |  48 |
| FreeBSD FreeBSD                                                                                       |  50 |
| VMware ESXi VMware ESXi                                                                               |  52 |
| MFT Conguration MFT Conguration                                                                       |  54 |
| mlxfwmanager - Firmware Update and Query Tool mlxfwmanager - Firmware Update and Query Tool           |  55 |
| Updating the Device Updating the Device                                                               |  61 |
| UPMF UPMF                                                                                             |  67 |

| UPMF Generation Flow UPMF Generation Flow                                                                                             |   68 |
|---------------------------------------------------------------------------------------------------------------------------------------|------|
| Updating Firmware Using an UPMF Updating Firmware Using an UPMF                                                                       |   73 |
| mlxarchive - Binary Files Compression Tool mlxarchive - Binary Files Compression Tool                                                 |   74 |
| mlxcong - Changing Device Conguration Tool mlxcong - Changing Device Conguration Tool                                                 |   76 |
| Examples of mlxcong Usage Examples of mlxcong Usage                                                                                   |   81 |
| Using mlxcong Using mlxcong                                                                                                           |   85 |
| mlxcong Commands mlxcong Commands                                                                                                     |   95 |
| MFT Supported Congurations and Parameters MFT Supported Congurations and Parameters                                                   |  100 |
| int - Firmware Burning Tool int - Firmware Burning Tool                                                                               |  102 |
| Burning a Firmware Image Burning a Firmware Image                                                                                     |  110 |
| Querying the Firmware Image Querying the Firmware Image                                                                               |  123 |
| Verifying the Firmware Image Verifying the Firmware Image                                                                             |  125 |
| Performing Checksum Calculation on Image/Device Performing Checksum Calculation on Image/Device                                       |  127 |
| Managing an Expansion ROM Image Managing an Expansion ROM Image                                                                       |  127 |
| Setting GUIDs and MACs Setting GUIDs and MACs                                                                                         |  129 |
| Setting the VSD Setting the VSD                                                                                                       |  141 |
| Disabling/Enabling Access to the Hardware Disabling/Enabling Access to the Hardware                                                   |  142 |
| Flash Operations Flash Operations                                                                                                     |  145 |
| Firmware Timestamping for Multi-Host Environment Firmware Timestamping for Multi-Host Environment                                     |  148 |
| int/mlxburn Limitations int/mlxburn Limitations                                                                                       |  151 |
| Secure Host Secure Host                                                                                                               |  151 |
| Secure Firmware Update Secure Firmware Update                                                                                         |  155 |
| Burning/Querying a Component Burning/Querying a Component                                                                             |  159 |
| mlxburn - Firmware Image Generator and Burner mlxburn - Firmware Image Generator and Burner                                           |  160 |
| mlxfwreset - Loading Firmware on 5th Generation Devices Tool mlxfwreset - Loading Firmware on 5th Generation Devices Tool             |  171 |
| mlxphyburn - Burning Tool for Externally Managed PHY mlxphyburn - Burning Tool for Externally Managed PHY                             |  178 |
| mlx_fpga - Burning and Debugging Tool for NVIDIA Devices with FPGA mlx_fpga - Burning and Debugging Tool for NVIDIA Devices with FPGA |  180 |
| cpldupdate - Tool for Programming On-Board CPLDs on NVIDIA Devices cpldupdate - Tool for Programming On-Board CPLDs on NVIDIA Devices |  186 |
| mstcongestion - Tool for Setting Congestion Mode and Action mstcongestion - Tool for Setting Congestion Mode and Action               |  188 |

| mlxprivhost - NIC Conguration by the Host Restriction Tool (Zero mlxprivhost - NIC Conguration by the Host Restriction Tool (Zero   |   189 |
|-------------------------------------------------------------------------------------------------------------------------------------|-------|
| mlxtokengenerator - Token Creation Tool mlxtokengenerator - Token Creation Tool                                                     |   192 |
| mlxdpa - DPA Applications Sign Tool mlxdpa - DPA Applications Sign Tool                                                             |   193 |
| mlxcableimgen - Cable Firmware Image Wrapper Generation Tool mlxcableimgen - Cable Firmware Image Wrapper Generation Tool           |   196 |
| Debug Utilities Debug Utilities                                                                                                     |   197 |
| fwtrace Utility fwtrace Utility                                                                                                     |   198 |
| mlxtrace Utility mlxtrace Utility                                                                                                   |   202 |
| mlxptrace Utility mlxptrace Utility                                                                                                 |   205 |
| mstdump Utility mstdump Utility                                                                                                     |   207 |
| mlxi2c Utility mlxi2c Utility                                                                                                       |   208 |
| i2c Utility i2c Utility                                                                                                             |   209 |
| mget_temp Utility mget_temp Utility                                                                                                 |   212 |
| mlxdump Utility mlxdump Utility                                                                                                     |   213 |
| mlxmcg Utility mlxmcg Utility                                                                                                       |   215 |
| pckt_drop Utility pckt_drop Utility                                                                                                 |   218 |
| mlxuptime Utility mlxuptime Utility                                                                                                 |   218 |
| wqdump Utility wqdump Utility                                                                                                       |   219 |
| mlxmdio Utility mlxmdio Utility                                                                                                     |   225 |
| mlxreg Utility mlxreg Utility                                                                                                       |   228 |
| mlxlink Utility mlxlink Utility                                                                                                     |   233 |
| mlxfwstress Utility mlxfwstress Utility                                                                                             |   266 |
| resourcedump Utility resourcedump Utility                                                                                           |   284 |
| resourceparse Utility resourceparse Utility                                                                                         |   289 |
| stedump Utility stedump Utility                                                                                                     |   296 |
| Cable Utilities Cable Utilities                                                                                                     |   303 |
| Working with Cables Working with Cables                                                                                             |   306 |
| mlxcables - Cables Tool mlxcables - Cables Tool                                                                                     |   307 |

| MTUSB Cable Board MTUSB Cable Board                                                                                           |   314 |
|-------------------------------------------------------------------------------------------------------------------------------|-------|
| Troubleshooting Troubleshooting                                                                                               |   316 |
| Appendixes Appendixes                                                                                                         |   322 |
| Assigning PSID Assigning PSID                                                                                                 |   323 |
| Remote Access to NVIDIA Devices Remote Access to NVIDIA Devices                                                               |   324 |
| Booting HCA Device in Livesh Mode Booting HCA Device in Livesh Mode                                                           |   337 |
| Burning a New Device Burning a New Device                                                                                     |   339 |
| Connect-IB Adapter Card Connect-IB Adapter Card                                                                               |   340 |
| ConnectX-4 onwards Adapter Cards Family ConnectX-4 onwards Adapter Cards Family                                               |   344 |
| Spectrum or Switch-IB 2 Switch Systems Spectrum or Switch-IB 2 Switch Systems                                                 |   348 |
| Switch-IB Switch System Switch-IB Switch System                                                                               |   352 |
| Generating Firmware Secure and NV LifeCycle Congurations Files Generating Firmware Secure and NV LifeCycle Congurations Files |   356 |
| Updating Firmware Using ethtool/devlink and .mfa2 File Updating Firmware Using ethtool/devlink and .mfa2 File                 |   357 |
| Document Revision History Document Revision History                                                                           |   362 |
| Release Notes Revision History Release Notes Revision History                                                                 |   362 |
| MFT Release Notes Change Log History MFT Release Notes Change Log History                                                     |   362 |
| MFT Bug Fixes History MFT Bug Fixes History                                                                                   |   398 |
| User Manual Revision History User Manual Revision History                                                                     |   416 |
| Document Conventions and Related Documents Document Conventions and Related Documents                                         |   422 |
| Legal Notices and 3rd Party Licenses Legal Notices and 3rd Party Licenses                                                     |   424 |

## Overview

The NVIDIA ®  Firmware Tools (MFT) package is a set of rmware management and debug tools for NVIDIA devices. The document describes MFT features, tools content and conguration.

The documentation here relates to:

- Release Notes
- User Manual

## Intended Audience

This manual is intended for system administrators responsible for managing and debugging rmware for NVIDIA devices.

See also Document Conventions and Related Documents.

## Software Download

To download product software, please refer to the Firmware Tools (MFT) product page.

## Document Revision History

A list of the changes made to the user manual are provided in User Manual Revision History.

## Release Notes

These are the release notes for NVIDIA ®  Firmware Tools (MFT). MFT supports the following operating systems: Linux, Windows, VMware ESXi and FreeBSD. Please see the supported platform table for further details.

The tools functionality is identical in all operating systems unless otherwise noted.

## Release Notes Update History

| Revision    | Date              | Description                                                                       |
|-------------|-------------------|-----------------------------------------------------------------------------------|
| 4.30.0- 139 | November 11, 2024 | Initial release of this Release Notes version. This version introduces Bug Fixes. |

## General Information

## Package Tools

The following is a list of the available tools in the package, together with a brief description of each tool. The tools apply to single switch systems or adapter cards.

The MFT tools do not provide cluster wide functionality.

| Categor y                         | Tool    | Description                                                                                                                                                                               | Operating System   |
|-----------------------------------|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------|
| MST Service                       | mst     | Lists the available mst devices Start/stop the register access driver for Linux and VMware ESXi OSs.                                                                                      | All                |
| Firmwar e Update and Congu ration | mlxburn | This tool provides the following functions: Generating a standard or customized rmware image for burning in .bin format Burning an image to the Flash attached to an HCA or switch device | All                |

| Categor y                        | Tool          | Description                                                                                                                                                                                                                     | Operating System      |
|----------------------------------|---------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------|
|                                  |               | Querying the rmware version loaded on a device Displaying the Vital Product Data (VPD) of a network adapter                                                                                                                     |                       |
|                                  | int           | This tool burns a rmware binary image or an expansion ROM image to the Flash of a network adapter/ switch device. It includes query functions to the burnt rmware image and to the binary image le.                             | All                   |
|                                  | mlxcon g      | Allows the user to change some of the device congurations without having to create and burn a new rmware.                                                                                                                       | All                   |
|                                  | mlxfwma nager | The mlxfwmanager is a rmware update and query utility. It provides a simple 'single click' rmware update functionality. Note: The same tool with embedded rmware binaries is released separately and is named mlxup.            | All                   |
|                                  | mlxarchiv e   | The mlxarchive tool allows the user to create a le with the mfa2 extension. The new le contains several binary les of a given rmware for dierent adapter cards.                                                                 | Linux Windows FreeBSD |
|                                  | mlxphyb urn   | A tool for burning externally managed PHY                                                                                                                                                                                       | Linux                 |
|                                  | mlx_fpga      | A tool for burning and debugging devices with FPGA. It allows the user to burn their own hardware code on an FPGA integrated with HCA board. It also provides the user with read/write registers in the QDR memory of the FPGA. | Linux                 |
|                                  | cpldupda te   | A tool for programing on board CPLDs for NVIDIA devices for the OEM packages only.                                                                                                                                              | Linux                 |
| Debug and Diagnos tics Utilities | itrace        | Extracts and prints trace messages generated by the rmware of a ConnectX-3 adapter cards.                                                                                                                                       | All                   |
| Debug and Diagnos tics Utilities | fwtrace       | Extracts and prints trace messages generated by the rmware of 5th generation devices                                                                                                                                            | Linux Windows FreeBSD |

| Categor y   | Tool        | Description                                                                                                                                                           | Operating System      |
|-------------|-------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------|
|             | mlxtrace    | Dumps trace messages generated by the device hardware.                                                                                                                | All                   |
|             | mlxdump     | Dumps device internal conguration registers. The dump le can be used by the Support team for hardware troubleshooting.                                                | All                   |
|             | mlxmcg      | Displays the current multicast groups and ow steering rules congured in the device. Target users: Developers of Flow Steering aware applications.                     | All                   |
|             | wqdump      | Dumps the current QP contexts and Work Queues of ConnectX family network adapter cards and Connect-IB adapter cards.                                                  | All                   |
|             | i2c         | Generates an i2c transaction using an mtusb usb to i2c adapter or using the device internal i2c compatible master                                                     | Linux Windows FreeBSD |
|             | mlxi2c      | Scans the i2c bus Routes the i2c bus of an externally managed InniscaleIV/SwitchX system to connect to the switch silicon.                                            | Linux Windows         |
|             | mget_te mp  | Reads the hardware temperature from NVIDIA devices internal sensors and prints the reading in Celsius degrees.                                                        | All                   |
|             | pckt_dro p  | Corrupts the next transmitted packet from the ConnectX family network adapter cards and Connect-IB adapter cards.                                                     | All                   |
|             | mlxuptim e  | Prints NVIDIA devices' up time and measured/congured core clock frequency                                                                                             | All                   |
|             | mlxfwres et | Loads the rmware after rmware update on ISFU capable devices. (5th generation devices)                                                                                | Linux Windows FreeBSD |
|             | mlxmdio     | Reads/writes MDIO registers (Clause 45) on boards with externally managed PHY                                                                                         | All                   |
|             | mlxreg      | Exposes supported access registers, and allows users to obtain information regarding the registers elds and attributes, and to set and get data with specic register. | All                   |

| Categor y   | Tool           | Description                                                            | Operating System   |
|-------------|----------------|------------------------------------------------------------------------|--------------------|
|             | mstdum p       | Dumps device internal conguration data.                                | All                |
|             | mcra           | Reads/writes a single word from/to a device conguration register space | All                |
|             | mlxcable s     | Reads/writes NVIDIA cable registers and queries the cables info        | All                |
|             | mlxlink        | Displays and congures port related data at the physical layer.         | All                |
|             | mlxvpd         | Reads PCI device VPD                                                   | All                |
|             | mlxprivh ost   | Enables the user to restrict the hosts from conguring the NIC.         | Linux              |
|             | resource dump  | Extracts and prints data segments generated by the rmware.             | Linux Windows      |
|             | resource parse | Parses and prints data segments content.                               | Linux Windows      |
|             | stedump        | A packet simulator for host NIC steering solutions.                    | Linux              |

Detailed installation instructions along with complete descriptions of the various tools in the package can be found in the Firmware Tools User Manual.

## Software Dependencies

| Software Package      | Required Version         |
|-----------------------|--------------------------|
| Linux                 |                          |
| Kernel sources        | Machine's kernel version |
| OFED / MLNX_OFED 1, 2 | 1.5.0 or later           |
| Perl                  | 5.24 or later            |
| Python 3              | 2.6 or later             |
| lsusb 4               |                          |
| rpmbuild              |                          |
| xz 5                  |                          |

| Software Package   | Required Version   |
|--------------------|--------------------|
| Windows            |                    |
| NVIDIA WinOF 6     | 3.0.0 or later     |
| VMware ESXi        |                    |
| Python             | 2.6 or later       |

## Notes:

1. OFED can be downloaded from http://www.openfabrics.org. Note that installing OFED is not required if you wish to install MFT without In-Band capabilities.
2. For the 'mst ib add' command to run, one of the MLN\_OFED packages 'ibutils' or 'ibutils2' or 'inniband-diags' should be installed and available in the PATH. (For details on MLNX\_OFED installation, visit https://docs.nvidia.com/networking/category/mlnxofedib.)
3. Required for the mlxmcg tool only.
4. Required for the mtusb device usage.
5. For creating UPMF (update package for NVIDIA rmware).
6. WinOF is required only for In-Band access. The package can be downloaded fromthe WinOF page..
7. Python 2.x is now end-of-life and no longer supported by MFT. To use the latest and up-to-date MFT tools, we recommend you use Python 3.x.

## Dependencies

## 3rd Part MFT Dependencies

| Component name   | Component version name                          | Home Page            | License names   |
|------------------|-------------------------------------------------|----------------------|-----------------|
| 0.6.0            | https://github.com/open-source- parsers/jsoncpp | MIT License          | JSON-CPP        |
| 1.1.1l           | http://www.openssl.org/                         | The Open SSL License | OpenSSL         |

| Component name   | Component version name            | Home Page                   | License names   |
|------------------|-----------------------------------|-----------------------------|-----------------|
| v5.32.0          | http://www.perl.org/              | Artistic License 1.0 (Perl) | Perl            |
| 3.33.0           | http://sqlite.org/                | Public Domain               | SQLite          |
| 5.0.4            | http://tukaani.org/xz/            | Public Domain               | XZ Utils        |
| 7.79.1           | https://curl.se/                  | curl License                | Curl            |
| 4.1              | http://ndevilla.free.fr/iniparser | MIT License                 | Iniparser       |
| 2.4.1            | http://www.libexpat.org/          | MIT License                 | Libexpat        |
| 2.9.10           | http://www.xmlsoft.org/           | MIT License                 | libxml2         |
| Zlib 1.2.11      | http://www.zlib.net/              | zlib License                |                 |

## Supported Operating Systems and Platforms

MFT is supported on the following platforms:

## Table Legend:

| + (Green)   | Supported and tested     |
|-------------|--------------------------|
| ** (Orange) | Supported but not tested |
| *** Blue    | Partially tested         |

## Supported Operating Systems and Platforms

| OS            | Platform   | Status   |
|---------------|------------|----------|
| RH/Centos 8.0 | ARM        | +        |
| RH/Centos 8.0 | PPC64LE    | **       |
| RH/Centos 8.0 | x86_64     | +        |
| RH/Centos 8.1 | PPC64LE    | **       |
| RH/Centos 8.1 | x86_64     | +        |

| OS             | Platform   | Status   |
|----------------|------------|----------|
| RH/Centos 8.2  | x86_64     | +        |
| RH/Centos 8.2  | PPC64LE    | +        |
| RH/Centos 8.3  | PPC64LE    | **       |
| RH/Centos 8.3  | x86_64     | +        |
| RH/Centos 8.4  | PPC64LE    | **       |
| RH/Centos 8.4  | x86_64     | +        |
| RH/Centos 8.5  | PPC64LE    | **       |
| RH/Centos 8.5  | x86_64     | +        |
| RH/Centos 8.6  | x86_64     | +        |
| RH/Centos 8.6  | PPC64LE    | +        |
| RH/Centos 8.7  | x86_64     | **       |
| RH/Centos 8.7  | PPC64LE    | +        |
| RH/Centos 8.8  | x86_64     | +        |
| RH/Centos 8.8  | PPC64LE    | **       |
| RH/Centos 8.8  | ARM64      | +        |
| RH/Centos 8.9  | x86_64     | +        |
| RH/Centos 8.9  | PPC64LE    | +        |
| RH/Centos 8.9  | ARM64      | +        |
| RH/Centos 8.10 | x86_64     | +        |
| RH/Centos 8.10 | PPC64LE    | +        |
| RH/Centos 8.10 | ARM64      | +        |
| RH/Centos 9.0  | x86_64     | +        |
| RH/Centos 9.0  | PPC64LE    | +        |
| RH/Centos 9.1  | x86_64     | +        |
| RH/Centos 9.1  | PPC64LE    | +        |
| RH/Centos 9.2  | x86_64     | +        |
| RH/Centos 9.2  | PPC64LE    | +        |
| RH/Centos 9.2  | ARM64      | +        |

| OS                           | Platform   | Status   |
|------------------------------|------------|----------|
| RH/Centos 9.3                | x86_64     | +        |
| RH/Centos 9.3                | PPC64LE    | +        |
| RH/Centos 9.3                | ARM64      | +        |
| RH/Centos 9.4                | x86_64     | +        |
| RH/Centos 9.4                | PPC64LE    | +        |
| RH/Centos 9.4                | ARM64      | +        |
| Centos Stream v8 - Community | x86_64     | **       |
| Centos Stream v8 - Community | PPC64LE    | **       |
| Centos Stream v9 - Community | x86_64     | +        |
| Centos Stream v9 - Community | ARM64      | +        |
| Centos Stream v9 - Community | PPC64LE    | **       |
| OEL 7.9                      | x86_64     | +        |
| OEL 8.4                      | x86_64     | +        |
| OEL 8.6                      | x86_64     | +        |
| OEL 8.7                      | x86_64     | +        |
| OEL 8.8                      | x86_64     | +        |
| OEL 9.0                      | x86_64     | +        |
| OEL 9.1                      | x86_64     | +        |
| OEL 9.2                      | x86_64     | +        |
| Fedora 32 - Community        | x86_64     | +        |
| Fedora 35 - Community        | x86_64     | **       |
| Sles15 SP2                   | x86_64     | +        |
| Sles15 SP2                   | PPC64LE    | +        |
| Sles15 SP3                   | PPC64LE    | +        |
| Sles15 SP3                   | x86_64     | +        |
| Sles15 SP4                   | PPC64LE    | +        |
| Sles15 SP4                   | x86_64     | **       |
| Sles15 SP5                   | PPC64LE    | +        |

| OS                             | Platform   | Status   |
|--------------------------------|------------|----------|
| Sles15 SP5                     | x86_64     | +        |
| Sles15 SP6                     | PPC64LE    | +        |
| Sles15 SP6                     | x86_64     | +        |
| EulerOS V2.0 SP9 - Community   | x86_64     | **       |
| EulerOS V2.0 SP10 - Community  | x86_64     | +        |
| EulerOS V2.0 SP11              | x86_64     | +        |
| EulerOS V2.0 SP12              | x86_64     | +        |
| EulerOS V2.0 SP12              | ARM64      | +        |
| OpenEuler 20.3 SP1 - Community | x86_64     | **       |
| OpenEuler 20.3 SP3             | x86_64     | +        |
| OpenEuler 22.3 LTS             | x86_64     | +        |
| OpenEuler 22.3 SP1             | x86_64     | +        |
| Ubuntu 16.04 - Community       | x86_64     | **       |
| Ubuntu 16.04 - Community       | PPC64LE    | +        |
| Ubuntu 18.04                   | x86_64     | +        |
| Ubuntu 18.04                   | PPC64LE    | +        |
| Ubuntu 18.04                   | ARM64      | +        |
| Ubuntu 20.04                   | PPC64LE    | +        |
| Ubuntu 20.04                   | ARM64      | +        |
| Ubuntu 20.04                   | x86_64     | +        |
| Ubuntu 22.04                   | x86_64     | +        |
| Ubuntu 23.10                   | x86_64     | +        |
| Ubuntu 24.04                   | x86_64     | +        |
| Ubuntu 24.04                   | ARM        | +        |
| Ubuntu 24.04                   | PPC64LE    | **       |
| BCLinux 21.10 SP2              | x86_64     | +        |
| BCLinux 21.10 SP2              | ARM        | **       |
| BCLinux 22.10 SP2              | x86_64     | +        |

| OS                        | Platform   | Status   |
|---------------------------|------------|----------|
| BCLinux 22.10 SP2         | ARM        | +        |
| Debian 9.13               | x86_64     | +        |
| Debian 10.8               | x86_64     | +        |
| Debian 10.9               | x86_64     | +        |
| Debian 10.13              | x86_64     | +        |
| Debian 10.13              | ARM        | +        |
| Debian 11.3               | Arm        | +        |
| Debian 11.3               | x86_64     | +        |
| Debian 12.1               | x86_64     | +        |
| Debian 12.1               | ARM        | +        |
| Debian 12.5               | x86_64     | +        |
| Debian 12.5               | ARM        | +        |
| Citrix server 8.2         | x86_64     | +        |
| Anolis 8.4 - Community    | x86_64     | **       |
| Anolis 8.6                | x86_64     | +        |
| Anolis 8.6                | ARM        | +        |
| Korg 6.8                  | x86_64     | +        |
| Korg 6.8                  | ARM        | +        |
| Rocky 9.2                 | x86_64     | +        |
| Rocky 9.2                 | ARM        | +        |
| TKLinux 3.3               | x86_64     | +        |
| TKLinux 3.3               | ARM        | **       |
| OpenSUSE 15.3 - Community | x86_64     | **       |
| Photon 3.0 - Community    | x86_64     | **       |
| CTYunOS2                  | x86_64     | +        |
| CTYunOS2                  | ppc64le    | **       |
| CTYunOS3                  | x86_64     | **       |
| CTYunOS3                  | ARM        | +        |

| OS                       | Platform   | Status   |
|--------------------------|------------|----------|
| Mariner 2.0              | x86_64     | +        |
| Alma 8.5                 | x86_64     | **       |
| KylinOS v10 SP2          | x86_64     | +        |
| KylinOS v10 SP3          | x86_64     | +        |
| KylinOS v10 SP3          | ARM        | +        |
| Allinux 3.2              | x86_64     | +        |
| Allinux 3.2              | ppc64le    | +        |
| DriveOS 6.0.5.0          | x86_64     | +        |
| DriveOS 6.0.5.0          | ARM        | +        |
| UOS v20 1040d -Community | x86_64     | +        |
| UOS v20 1060a            | x86_64     | +        |
| UOS v20 1060a            | ARM        | **       |
| UOS v20 1060e            | x86_64     | +        |
| UOS v20 1060e            | ARM        | **       |
| UOS v20 1021e            | x86_64     | +        |
| UOS v20 1021e            | ARM        | **       |
| Windows Server 2016      | 64 Bit     | +        |
| Windows Server 2019      | 64 Bit     | +        |
| Windows Server 2022      | 64 Bit     | +        |
| Windows Server 2025      | x86_64     | +        |
| Windows Server AH2023    | 64 Bit     | +        |
| Windows Server AH2022    | 64 Bit     | +        |
| Windows Server AH2021    | 64 Bit     | +        |
| Windows Server AH2020    | 64 Bit     | +        |
| Windows 10 21H2          | 64 Bit     | +        |
| Windows 10 22H2          | 64 Bit     | +        |
| Windows 10 1809          | 64 Bit     | +        |
| Windows 11 21H2          | 64 Bit     | +        |

| OS                                       | Platform   | Status   |
|------------------------------------------|------------|----------|
| Windows 11 22H2                          | 64 Bit     | +        |
| Windows 11 23H2                          | 64 Bit     | +        |
| Windows 11 24H2                          | 64 Bit     | +        |
| WinPE 4.0                                | 32 Bit     | +        |
| WinPE 4.0                                | 64 Bit     | +        |
| WinPE 5.0                                | 32 Bit     | +        |
| WinPE 5.0                                | 64 Bit     | +        |
| WinPE 5.1                                | 32 Bit     | +        |
| WinPE 5.1                                | 64 Bit     | +        |
| WinPE 10                                 | 32 Bit     | +        |
| WinPE 10                                 | 64 Bit     | +        |
| VMware ESXi 7.0 u3 Native (Vsphere 2021) | 64 Bit     | +        |
| VMware ESXi 8.0 Native (Vsphere 2022)    | 64 Bit     | +        |
| VMware ESXi 8.0 Native (Vsphere 2022)    | ARM        | +        |
| VMware ESXi 8.0 u1 Native (Vsphere 2022) | 64 Bit     | +        |
| VMware ESXi 8.0 u1 Native (Vsphere 2022) | ARM        | +        |
| VMware ESXi 8.0 u2 Native (Vsphere 2022) | x86_64     | +        |
| VMware ESXi 8.0 u2 Native (Vsphere 2022) | ARM        | +        |
| VMware ESXi 8.0 u3 Native                | 64 Bit     | +        |
| VMware ESXi 8.0 u3 Native                | ARM        | +        |
| FreeBSD 14.0-STABLE                      | x86_64     | +        |
| FreeBSD 15-CURRENT                       | x86_64     | +        |
| MLNX-OS 3.12.1000                        | 64 Bit     | +        |
| SONiC 202311                             | 64 Bit     | **       |
| Cumulus 5.9                              | 64 Bit     | +        |
| NV-OS 25.02.1000                         | 64 Bit     | **       |
| DVS 4.7.1000                             | 64 Bit     | +        |
| FreeBSD 14.0-STABLE                      | amd64      | +        |

| OS                     | Platform   | Status   |
|------------------------|------------|----------|
| FreeBSD 15.0-CURRENT   | amd64      | +        |
| Korg6.10               | X86_64     | +        |
| Korg6.11               | X86_64     | +        |
| Mariner 3.0            | X86_64     | +        |
| OpenEuler 22.03-SP3    | X86_64     | +        |
| OpenEuler 22.03.LTS    | X86_64     | +        |
| VMware ESXi 9.0 Native | x86        | +        |
| Xenserver 8.2          | X86_64     | +        |

## Supported Flash Types

MFT supports the following Flash types.

| Vendor     | Flash Family   | Tested P/N                 |
|------------|----------------|----------------------------|
| Winbond    | W25QxxBV       | W25Q32FVSSIG               |
| Winbond    | W25QxxBV       | W25Q32FVSSIGS              |
| Winbond    | W25QxxBV       | W25Q32FVSSIGT              |
| Winbond    | W25QxxBV       | W25Q128FVSIGS              |
| Winbond    | W25Qxxx        | W25Q256JVBIMT              |
| Winbond    | W25Qxxx        | W25Q128JVSIQ               |
| Macronicx  | MX25L16xxx     | MX25L12845GM2I-08G         |
| Macronicx  | MX25Lxxx       | MX25L25645GXDI-08G         |
| Micron     | N25Q0xxx       | MT25QL128ABA1ESE-0SIT      |
| ISSI       | IS25LPxxx      | IS25LP128-JBLE SPA# U1323A |
| ISSI       | IS25WPxxx      | IS25WP256E-RHLE            |
| Cypress    | S25FL256L      | S25FL256LDPBHV023          |
| Cypress    | S25FL256L      | S25FL128SAGMFVG00          |
| Gigadevice |                | GD25LB256EBFRY             |

| Vendor   | Flash Family   | Tested P/N    |
|----------|----------------|---------------|
|          |                | GD25B256DFIGR |

## Supported Interface Cards (NICs)

With respect to MFT, NVIDIA NIC devices are divided into two groups: Group I and Group II (4th generation and 5th generation, respectively). The ICs are listed in the following table:

| IC Group                | IC Device                                                                                                                                                                                                                                                                                                                                                                                                         |
|-------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Group II/5th Generation | Adapter Cards: NVIDIA BlueField-3 NVIDIA BlueField-2 NVIDIA BlueField NVIDIA ConnectX-7 NVIDIA ConnectX-6 Lx NVIDIA ConnectX-6 Dx NVIDIA ConnectX-6 NVIDIA ConnectX-5 NVIDIA ConnectX-4 Lx NVIDIA ConnectX-4 NVIDIA Connect-IB Switch Systems: NVIDIA Quantum-3 NVIDIA Quantum-2 NVIDIA Quantum NVIDIA Spectrum-4 NVIDIA Spectrum-3 NVIDIA Spectrum-2 NVIDIA Spectrum NVIDIA Switch-IB 2 NVIDIA Switch-IB Retimer |
| Group I/4th Generation  | Adapter Cards: NVIDIA ConnectX-3 NVIDIA ConnectX-3 Pro Switch Systems: NVIDIA SwitchX-2                                                                                                                                                                                                                                                                                                                           |

## Supported Adapter Cards Firmware Versions

MFT supports the following NVIDIA® network adapter cards:

| Adapter Card   | Bundled Firmware Version   |
|----------------|----------------------------|
| BlueField®-3   | 32.43.1014                 |
| BlueField®-2   | 24.43.1014                 |
| ConnectX-7     | 28.43.1014                 |
| ConnectX-6 Lx  | 26.43.1014                 |
| ConnectX-6 Dx  | 22.43.1014                 |
| ConnectX-6     | 20.43.1014                 |

The following are the supported legacy HCAs and rmware versions:

| HCAs                                      | Firmware Version   | FlexBoot Version   | UEFI Version   |
|-------------------------------------------|--------------------|--------------------|----------------|
| NVIDIA ConnectX-5 / NVIDIA ConnectX- 5 Ex | 16.35.4030         | 3.6.902            | 14.29.15       |
| NVIDIA BlueField                          | 18.33.1048         | 3.6.502            | 14.26.17       |
| ConnectX-4 Lx                             | 14.32.1010         | 3.6.502            | 14.25.17       |
| ConnectX-4                                | 12.28.2006         | 3.6.102            | 14.22.14       |
| ConnectX-3/ConnectX-3 Pro                 | 2.42.5000          | 3.4.752            | N/A            |

To download the rmware binaries, please visit Firmware Downloads.

## Supported Switch Systems Software

The following are the Supported Switch Systems Software.

| Switch Software   | Version   |
|-------------------|-----------|
| MLNX-OS           | 3.12.1000 |

| Switch Software   | Version    |
|-------------------|------------|
| SONIC             | 202311     |
| Cumulus           | 5.9        |
| DVS               | 4.7.1000   |
| NV_OS             | 25.02.1000 |

## Changes and New Features

| Component/ Tool             | Description                                                                                                                                                                                                                                                                                                                                        | Operating System   |
|-----------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------|
| Rev. 4.30.0                 | Rev. 4.30.0                                                                                                                                                                                                                                                                                                                                        | Rev. 4.30.0        |
| int                         | Detect ConnectX location using straps. If a device is multi ASIC system component, display its geographical address to the user. Example (for a ASIC platform device): Geographical Address: ASIC 3 Note that for a device that is not multi ASIC system component, no such data will be displayed.                                                | All                |
| int                         | Added the option to enable the user to query the certicate status after burning the DPA cert. This tool will print a list of all the certicates and their metadata. If the command includes cert uidd, the certicate will be written to the provided le. Command: flint -d <device_name> --component_type digital_cacert [--cert_uuid <cert uuid>] | All                |
| mlxreg                      | Added the option --overwrite for sending a SET command without sending an initial GET command that lls the unspecied non-index elds. Example: mlxreg -d <device_name> --reg_name MNVIA --overwrite --set "writer_id=9"                                                                                                                             | All                |
| resourceparse/re sourcedump | Added the option --out-dir to write each segment into a dierent le under the supplied directory.                                                                                                                                                                                                                                                   | All                |

| Component/ Tool   | Description                                                                                                                                                                                                                                                                                                     | Operating System   |
|-------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------|
|                   | Examples: resourcedump dump -d <device_name> -s <segment> --out-dir <output_directory> resourceparse -d <dump_file> -p map - -out-dir <output_directory>                                                                                                                                                        |                    |
|                   | Added the option --hide-segment-header to hide segment header from ADB parse output.                                                                                                                                                                                                                            | All                |
| General           | Implemented new reset ow for PCIe Switch and Connect-X devices to reset the device using HOT reset mechanism.                                                                                                                                                                                                   | All                |
| General           | Added the option to allow users to burn the QM3 FW on the BMC server using the Redsh interface.                                                                                                                                                                                                                 | All                |
| General           | Added support for recovering a device from Zombiesh mode. A device in Zombiesh mode exposes the functional device ID (i.e. it looks like a functional device, though it does not have valid rmware running on it). To recover a device from Zombiesh mode, run the following int command: flint -ocr -d -i -y b | All                |

## MFT Bug Fixes in this Version

No new bug xes were introduced in this version. For a list of old Bug Fixes, please see MFT Bug Fixes History.

For a list of old Bug Fixes, please see MFT Bug Fixes History.

| Internal Ref.   | Description                                                                  |
|-----------------|------------------------------------------------------------------------------|
| 409164 6        | Description: Changed the eld name in code from dp_st_lane0 to dp_st_lane[0]. |
|                 | Keywords: mlxlink,, DataPath,dp_st_lane0, dp_st_lane[0]                      |

| Internal Ref.   | Description                                                              |
|-----------------|--------------------------------------------------------------------------|
|                 | Discovered in Version: 4.28.0                                            |
|                 | Fixed in Release: 4.30.0                                                 |
| 407894 6        | Description: Added handling interrupts between burning chunks to cables. |
| 407894 6        | Keywords: interrupts, burning chunks                                     |
| 407894 6        | Discovered in Version: 4.28.0                                            |
| 407894 6        | Fixed in Release: 4.30.0                                                 |
| 395334 2        | Description: Removed support for OpenSSL engine.                         |
| 395334 2        | Keywords: OpenSSL engine                                                 |
| 395334 2        | Discovered in Version: 4.29.0                                            |
| 395334 2        | Fixed in Release: 4.30.0                                                 |

## MFT Known Issues

The following table provides a list of known issues and limitations.

|   Internal Ref. No. | Issue                                                                                                                                                                                                                                                                                              |
|---------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|             4129306 | Description: Autocomplete feature is not working as expected for Ubuntu 24.10. Error massages might appear (for example: /etc/bash_completion.d/mft/mft_base_autocomplete: No such le or directory). MFT functionalities are all working as expected, only autocomplete on Ubuntu 24.10 is aected. |
|             4129306 | ln -snf /usr/etc/bash_completion.d/* /etc/bash_completion.d/                                                                                                                                                                                                                                       |
|             4129306 | Keywords: Autocomplete, Ubuntu                                                                                                                                                                                                                                                                     |
|             4129306 | Discovered in Version: 4.30.0-139                                                                                                                                                                                                                                                                  |
|             4089179 | Description: When using mlxlink with --show_module(-m) ag, Rx/TX Power Current [dBm] elds show the same output for all lanes.                                                                                                                                                                      |
|             4089179 | Workaround: To get the Power Current values, use mlxreg with PDDR register indexes:                                                                                                                                                                                                                |

|   Internal Ref. No. | Issue                                                                                                                                                                                       |
|---------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|                     | page_select=3, module_info_ext=1, local_port=<local_port> and read rx_power_lane<lane_num>/tx_power_lane<lane_num> to get the data for each lane. For example: mlxreg -d /dev/mst/hgx-isr1- |
|                     | Keywords: mlxlink, Rx/TX Power Current                                                                                                                                                      |
|                     | Discovered in Version: 4.29.0-131                                                                                                                                                           |
|             3262855 | Description: The mlxfwreset tool might fail when using PPC64LE on the RH 8.7 operating system.                                                                                              |
|             3262855 | Workaround: N/A                                                                                                                                                                             |
|             3262855 | Keywords: mlxfwreset, PPC64LE                                                                                                                                                               |
|             3262855 | Discovered in Version: 4.29.0-131                                                                                                                                                           |
|             3926386 | Description: Secure boot devices, such as ConnectX7 and above, does not expose the PXE/UEFI ROM data version by running int on IMG le.                                                      |
|             3926386 | Workaround: N/A                                                                                                                                                                             |
|             3926386 | Keywords: ConnectX7, PXE/UEFI ROM data, IMG le                                                                                                                                              |
|             3926386 | Discovered in Version: 4.29.0-131                                                                                                                                                           |
|             3886315 | Description: '--sync 0' argument must be specied when resetting or shutting down the Arm.                                                                                                   |
|             3886315 | Workaround: N/A                                                                                                                                                                             |
|             3886315 | Keywords: mlxfwreset, sync 0, ARM                                                                                                                                                           |
|             3886315 | Discovered in Version: 4.28.0-92                                                                                                                                                            |
|             3872303 | Description: Activation of MMS4X00-NS transceivers may fail with rc=8 following multiple "Activating burned FW image..." prints.                                                            |

|   Internal Ref. No. | Issue                                                                                                                                                                |
|---------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|                     | Workaround: Reset the Switch/HCA to activate the new rmware on the cable.                                                                                            |
|                     | Keywords: MMS4X00-NS                                                                                                                                                 |
|                     | Discovered in Version: 4.28.0-92                                                                                                                                     |
|             3743317 | Description: Reset ow is not supported when Hotplug is enabled. The NIC driver reports an error state using the 'negotiation dis-acknowledgment' MFRL register       |
|             3743317 | Workaround: N/A                                                                                                                                                      |
|             3743317 | Keywords: Reset ow, Hotplug                                                                                                                                          |
|             3743317 | Discovered in Version: 4.26.1                                                                                                                                        |
|             3738146 | Description: mlxfwreset does not support MRSR-6 when using Quantum-3 and Spectrum-4 based switch systems.                                                            |
|             3738146 | Workaround: N/A                                                                                                                                                      |
|             3738146 | Keywords: mlxfwreset, MRSR-6                                                                                                                                         |
|             3738146 | Discovered in Version: 4.26.1                                                                                                                                        |
|             3641618 | Description: Running a command triggers the following error message: /lib/libgcc_s.so.1: version GCC_4.5.0 required by /usr/local/lib/gcc12/libstdc++.so.6 not found |
|             3641618 | Workaround: Run the following command: export LD_LIBRARY_PATH=/usr/local/lib/gcc12:$LD_LIBRARY_PA TH                                                                 |
|             3641618 | Keywords: libstd, gcc, mft, libgcc                                                                                                                                   |
|             3641618 | Discovered in Version: 4.26.0                                                                                                                                        |
|             3549141 | Description: mlxfwreset usage by the Prometheus PCIe switch is currently not supported.                                                                              |
|             3549141 | Workaround: N/A                                                                                                                                                      |
|             3549141 | Keywords: mlxfwreset, Prometheus PCIe switch                                                                                                                         |
|             3549141 | Discovered in Version: 4.25.0                                                                                                                                        |
|             3262855 | Description: The mlxfwreset tool might fail when using PPC64LE                                                                                                       |

|   Internal Ref. No. | Issue                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|---------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|                     | on the RH 8.7 operating system.                                                                                                                                                                                                                                                                                                                                                                                                                   |
|                     | Workaround: N/A                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|                     | Keywords: mlxfwreset, PPC64LE, RH 8.7                                                                                                                                                                                                                                                                                                                                                                                                             |
|                     | Discovered in Version: 4.25.0                                                                                                                                                                                                                                                                                                                                                                                                                     |
|             3090162 | Description: The PCIe Error Injection feature is not supported due to a security limitation.                                                                                                                                                                                                                                                                                                                                                      |
|                     | Workaround: N/A                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|                     | Keywords: PCI Error Injection                                                                                                                                                                                                                                                                                                                                                                                                                     |
|                     | Discovered in Version: 4.22.0                                                                                                                                                                                                                                                                                                                                                                                                                     |
|                     | Description: When using ConnectX-7 and later cards, the link should be fully down (not in polling state) for the loopback conguration can be applied.                                                                                                                                                                                                                                                                                             |
|             3446066 | Workaround: N/A                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|                     | Keywords: mlxlink                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|                     | Discovered in Version: 4.23.0                                                                                                                                                                                                                                                                                                                                                                                                                     |
|                     | Description: mlxfwreset does not work on mlnx-os/sonic/cumulus.                                                                                                                                                                                                                                                                                                                                                                                   |
|             3352983 | Workaround: N/A                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|                     | Keywords: mlxfwreset                                                                                                                                                                                                                                                                                                                                                                                                                              |
|                     | Discovered in Version: 4.23.0                                                                                                                                                                                                                                                                                                                                                                                                                     |
|                     | Description: Loading a new rmware may require running mlxfwreset , and in some cases rebooting or initiating a                                                                                                                                                                                                                                                                                                                                    |
|             3418112 | power- cycle.                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|                     | Workaround: N/A                                                                                                                                                                                                                                                                                                                                                                                                                                   |
|                     | Keywords: mlxfwreset                                                                                                                                                                                                                                                                                                                                                                                                                              |
|                     | Discovered in Version: 4.24.0                                                                                                                                                                                                                                                                                                                                                                                                                     |
|             3314750 | Description: When entering link speed values, you can specify a single value (i.e "HDR") or a list of values separated by commas (i.e "HDR, FDR, SDE"). In the current MFTshell version, the autocomplete feature suggesting possible values, only works for the rst value in a list of values separated by commas. Additionally, the autocompletion list includes all possible speeds. Some of them may not be supported by the device. Once the |

|   Internal Ref. No. | Issue                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
|---------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|                     | command is red, you will be notied in case the selected speed is not supported. Aected shell commands are: port speed port autonegotiation on speed port autonegotiation off speed Any inconvenience caused by these limitations will be addressed in future MFTshell updates.                                                                                                                                                                                                                                                                                                                     |
|                     | Workaround: When entering a link speed, you may press the key rst. This will provide you with all possible values. You can then select the desired link speed value, copy and paste it into the command prompt, and type a comma (,) to select the next speed. Repeat the process to form a list of all desired link speed values separated by commas. Once the command is red, the underlying MFT tool will inform you if the selected speed is not supported by the device. In addition, the help context for the aected shell commands includes detailed explanations of the available options. |
|                     | Keywords: mft-shell, link-speed                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|                     | Discovered in Version: 4.23.0                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
|             3188577 | Description: Some rmware scratchpad registers have been moved to a dierent location. Therefore, if you use your own utility to dump mstdumps, you must update your CSV le with the latest CSV, CSV2 les that are included in the MFT package. Otherwise, the mstdumps device will not retrieve the rmware version, and the FAEs will not be able to use NVIDIA internal tools to debug the error.                                                                                                                                                                                                  |
|             3188577 | Workaround: N/A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|             3188577 | Keywords: CSV, mstdump                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|             3188577 | Discovered in Version: 4.22.0                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
|             2787479 | Description: mlxcables shows the wrong rmware version for OSFP cables.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|             2787479 | Workaround: N/A                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
|             2787479 | Keywords: mlxcables, OSFP, rmware version                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
|             2787479 | Discovered in Version: 4.18.0                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |

|   Internal Ref. No. | Issue                                                                                                                                                      |
|---------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|
|             2823492 | Description: mlxfwreset is not supported on DPU with GPU boards.                                                                                           |
|             2823492 | Workaround: N/A                                                                                                                                            |
|             2823492 | Keywords: mlxfwreset                                                                                                                                       |
|             2823492 | Discovered in Version: 4.18.0                                                                                                                              |
|             2715716 | Description: mlxfwreset is not supported on secure-boot host devices.                                                                                      |
|             2715716 | Workaround: N/A                                                                                                                                            |
|             2715716 | Keywords: mlxfwreset                                                                                                                                       |
|             2715716 | Discovered in Version: 4.18.0                                                                                                                              |
|             2752916 | Description: The information of the IB/ETH protocols should not be stored on the same CSV le. Doing so will result in a mismatch on the columns of CSV le. |
|             2752916 | Workaround: N/A                                                                                                                                            |
|             2752916 | Keywords: mlxlink                                                                                                                                          |
|             2752916 | Discovered in Version: 4.18.0                                                                                                                              |
|             2838222 | Description: mlxfwreset is not supported on kernel 3.10.0- 1062.el7.x86_64 due to a kernel bug that leads to 'rescan' PCI operation to take a few minutes. |
|             2838222 | Workaround: N/A                                                                                                                                            |
|             2838222 | Keywords: mlxfwreset                                                                                                                                       |
|             2838222 | Discovered in Version: 4.18.0                                                                                                                              |
|             2703663 | Description: Running int commands on the hypervisor while a Virtual Machine is running with the same device (pass-through), may cause kernel panic.        |
|             2703663 | Workaround: N/A                                                                                                                                            |
|             2703663 | Keywords: int, kernel, VM                                                                                                                                  |
|             2703663 | Discovered in Version: 4.17.0                                                                                                                              |
|             2670833 | Description: Burning rmware using DMA might fail on virtual FreeBSD machines.                                                                              |
|             2670833 | Workaround: N/A                                                                                                                                            |
|             2670833 | Keywords: Firmware burning, DMA, FreeBS, VM                                                                                                                |

|   Internal Ref. No. | Issue                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
|---------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|                     | Discovered in Version: 4.17.0                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|             2484780 | Description: Conguring TX/RX_rate to 200GbE in test mode fails.                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|             2484780 | Keywords: 200GbE, Tx/Rx                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|             2484780 | Discovered in Version: 4.17.0                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|             2392334 | Description: Using the MFT with the --with-pcap option to install stedump utility requires the following third-party dependencies: Libraries and header les for the libpcap library Libraries and header les for Python development library Package Installer for Python (PIP) available                                                                                                                                                                                                                                            |
|             2392334 | Workaround: To install the third-party dependencies, perform the following: 1. Install libpcap-devel or libpcap-dev on Debian-based distributions. 2. Install python3-devel or python3-dev on Debian-based distributions. 3. Bootstrap the PIP installer in one of the following ways: On Python 3.4 or newer bootstrap it from the standard library by running the "python -m ensurepip" command. Install PIP with Linux Package Manager, for more details see: https://packaging.python.org/guides/installing-using-linux- tools/ |
|             2392334 | Keywords: stedump utility                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|             2392334 | Discovered in Version: 4.16.0                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|             2376425 | Description: Direct Device Assignment (DDA, ak.a. pass-through) facility is not supported in MFT, its usage may cause the host to reboot.                                                                                                                                                                                                                                                                                                                                                                                           |

| Internal Ref. No.   | Issue                                                                                                                                |
|---------------------|--------------------------------------------------------------------------------------------------------------------------------------|
|                     | Workaround: Burn the rmware in PF and then attach the HCA to the VM.                                                                 |
|                     | Keywords: DDA                                                                                                                        |
|                     | Discovered in Version: 4.16.0                                                                                                        |
| 2208845/2099263     | Description: mlxlink does not support test mode for 50GE-KR4 speed.                                                                  |
| 2208845/2099263     | Workaround: N/A                                                                                                                      |
| 2208845/2099263     | Keywords: mlxlink                                                                                                                    |
| 2208845/2099263     | Discovered in Version: 4.16.0                                                                                                        |
| -                   | Description: Port toggling with Inband devices using mlxlink fails and the following error is presented: "Unknown MAD error".        |
| -                   | Workaround: To avoid this issue, perform one of the following options: Use OpenSM (with or without -o) Use only active ports         |
| -                   | Keywords: Port toggling, mlxlink, Inband devices                                                                                     |
| -                   | Discovered in Version: 4.14.0-105                                                                                                    |
| 2234589             | Description: For Multi-Host systems, enabling the PRBS test mode causes network connectivity disconnection.                          |
| 2234589             | Workaround: Maintain another interface for enabling the link back.                                                                   |
| 2234589             | Keywords: mlxlink                                                                                                                    |
| 2234589             | Discovered in Version: 4.15.0                                                                                                        |
| 2167841             | Description: "mlxfwmanager --download" and "mlxfwmanager --online" commands are currently not functional on ESXi 7.0.                |
| 2167841             | Workaround: N/A                                                                                                                      |
| 2167841             | Keywords: mlxup/mlxfwmanager                                                                                                         |
| 2167841             | Discovered in Version: 4.14.3                                                                                                        |
| 2149437             | Description: When the SLTP conguration is wrongly set, the 'Bad status' explanation will not be presented (only error indication) to |

| Internal Ref. No.   | Issue                                                                                                                                                                                                    |
|---------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|                     | the user.                                                                                                                                                                                                |
|                     | Workaround: N/A                                                                                                                                                                                          |
|                     | Keywords: SLTP conguration                                                                                                                                                                               |
|                     | Discovered in Version: 4.14.2                                                                                                                                                                            |
|                     | Description: "mst server start" runs at foreground instead of the background on FreeBSD and VMWare ESXi OSes.                                                                                            |
| 1780276             | Workaround: Use '&' --> 'mst server start &'                                                                                                                                                             |
|                     | Keywords: 'mst server start', FreeBSD, VMWare ESXi                                                                                                                                                       |
|                     | Discovered in Version: 4.14.0-105                                                                                                                                                                        |
|                     | Description: The argparse module is installed by default in Python versions =>2.7 and >=3.2. In case an older Python version is used, the argparse module is not installed by default and therefore must |
| 2001890             | be manually installed.                                                                                                                                                                                   |
|                     | Keywords: Python, argparse module                                                                                                                                                                        |
|                     | Discovered in Version: 4.13.3                                                                                                                                                                            |
| 1923665 /           | Description: Force Mode does not work when using mlxlink in ConnectX-6 InniBand adapter cards.                                                                                                           |
|                     | Workaround: N/A                                                                                                                                                                                          |
| 1939791             | Keywords: mlxlink, Force Mode, ConnectX-6 IB                                                                                                                                                             |
|                     | Discovered in Version: 4.13.3                                                                                                                                                                            |
|                     | Description: Due to mst signing process, some executions might be slower than expected.                                                                                                                  |
|                     | Workaround : N/A                                                                                                                                                                                         |
| 1802662             |                                                                                                                                                                                                          |
|                     | Discovered in Version: 4.13.0                                                                                                                                                                            |
| 1431471             | Description: In ConnectX-5 adapter cards, the time-stamp capability using int, is supported only on the device using the "-d" ag, and not on the binary using the "-i" ag.                               |
|                     | Workaround : Use the '-d' ag to set the time-stamp.                                                                                                                                                      |
|                     | Keywords: int                                                                                                                                                                                            |

| Internal Ref. No.   | Issue                                                                                                                                    |
|---------------------|------------------------------------------------------------------------------------------------------------------------------------------|
|                     | Discovered in Version: 4.11.0                                                                                                            |
| 1442454             | Description: Occasionally, when running mstfwreset over a Multi- Host device, the driver remains down if the mstfwreset operation fails. |
| 1442454             | Workaround : N/A                                                                                                                         |
| 1442454             | Keywords: mstfwreset                                                                                                                     |
| 1442454             | Discovered in Version: 4.11.0                                                                                                            |
| -                   | Description: Running mstfwreset on ConnectX-5 Socket-Direct adapter cards on Windows OS is currently not functional.                     |
| -                   | Workaround : Reboot the server                                                                                                           |
| -                   | Keywords: mstfwreset, ConnectX-5 Socket-Direct                                                                                           |
| -                   | Discovered in Version: 4.8.0                                                                                                             |

## User Manual

MFT package is a set of rmware management and debug tools for NVIDIA ®  devices. MFT can be used for:

- Generating a standard or customized NVIDIA rmware image
- Querying for rmware information
- Burning a rmware image to a single NVIDIA device

The list of the available tools in the package can be found in the Release Notes document.

MFT - A Scheme of Operation

<!-- image -->

## Supported Operating Systems

Please refer to the release notes of your version for supported operating systems and platforms.

<!-- image -->

- Note

Unless explicitly specied, the usage of the tools is identical for all operating systems.

## MFTshell

<!-- image -->

- Note

This is an early alpha release of MFTshell with limited capabilities.

The MFTshell is a frontend for a variety of MFT tools. It is designed to be a starting point for entry-level users to become familiar with the functionality of the tools. In general, commands entered in the shell, result in the execution of the corresponding tool.

You can use the autocompletion feature of MFTshell by pressing the tab key. You may access helpful information by typing ".help" followed by the command on which you wish to receive helpful information.

## Access to Hardware Devices

The table below lists the NVIDIA ®  devices supported by MFT, the supporting tools, and the access methods to these devices.

| Device Type   | Product Name   | HW Access Method   | HW Access Method   | HW Access Method   |
|---------------|----------------|--------------------|--------------------|--------------------|
|               |                | PCI                | I2C                | In- Band           |

| Device Type            | Product Name          | HW Access Method   | HW Access Method   | HW Access Method   |
|------------------------|-----------------------|--------------------|--------------------|--------------------|
| HCA (InniBand)         | NVIDIA Connect-IB     | V                  | V                  | V                  |
| IB/ETH Network Adapter | NVIDIA ConnectX-3 Pro | V                  | V                  | V                  |
| IB/ETH Network Adapter | NVIDIA ConnectX-4     | V                  | V                  | V                  |
| IB/ETH Network Adapter | NVIDIA ConnectX-5     | V                  | V                  | V                  |
| IB/ETH Network Adapter | NVIDIA ConnectX-5 Ex  | V                  | V                  | V                  |
| IB/ETH Network Adapter | NVIDIA ConnectX-6     | V                  | V                  | V                  |
| IB/ETH Network Adapter | NVIDIA ConnectX-6 Dx  | V                  | V                  | V                  |
| IB/ETH Network Adapter | NVIDIA ConnectX-7     | V                  | V                  | V                  |
| IB/ETH Network Adapter | NVIDIA BlueField-2    | V                  | V                  | V                  |
| IB/ETH Network Adapter | NVIDIA BlueField-3    | V                  | V                  | V                  |
| Ethernet Adapter (NIC) | NVIDIA ConnectX-4 Lx  | V                  | V                  |                    |
| Ethernet Adapter (NIC) | NVIDIA ConnectX-6 Dx  | V                  | V                  |                    |
| Ethernet Adapter (NIC) | NVIDIA ConnectX-6 Lx  | V                  | V                  |                    |
| Ethernet Adapter (NIC) | NVIDIA ConnectX-7     | V                  | V                  |                    |
| Ethernet Adapter (NIC) | NVIDIA BlueField-2    | V                  | V                  |                    |
| Switch                 | NVIDIA Switch-IB ®    | V 1                | V                  | V                  |
|                        | NVIDIA Switch-IB 2    | V 1                | V                  | V                  |
|                        | NVIDIA Spectrum™      | V                  | V                  |                    |
|                        | NVIDIA Spectrum-2     | V                  | V                  |                    |
|                        | NVIDIA Spectrum-3     | V                  | V                  |                    |
|                        | NVIDIA Quantum        | V                  | V                  | V                  |

Note. V 1  indicates managed switch products only.MFT tools access NVIDIA devices via the PCI Express interface, via a USB to I2C adapter (P/N: MTUSB-1), or via vendor-specic MADs over the InniBand fabric (In-Band).

<!-- image -->

## Note

In-Band device access requires the local IB port to be in the ACTIVE state and connected to an IB fabric.

All MFT tools address the target hardware device using an mst device name. This name is assigned by running the command 'mst start' (in Windows, it is not required to run the 'mst start' command) for PCI and I2C access. In-Band devices can be assigned by running the 'mst ib add' command. In-Band devices can be assigned by running the 'mst ib add' command.

To list the available mst device names on the local machine, run 'mst status'. Local PCI devices may also be accessed using device aliases. Supported aliases are:

- PCI device 'bus:dev.fn' (e.g. 03:00.0)
- OFED RDMA device (e.g. mlx4\_0)
- Network interface with 'net-' prex (e.g. net-eth2)

Run mst status -v to list the devices and their available aliases. The format of an mst device name is as follows:

## Via PCI:

# mt4099\_pci\_crX

# mt4099\_pciconf0

where:

X is the index of the adapter on the machine.

\_crX devices access the adapter directly (recommended if possible)

\_pciconfX devices use conguration cycles to access the adapter

For example:

```
# mt25418_pci_cr0
```

Via USB to I2C adapter: For example, mtusb-1.

Via Remote device:

```
/dev/mst/mft:
```

23108 , @dev@mst@mt4103\_pci\_cr0

Via ibdr device: For example, /dev/mst/CA\_MT4113\_server1\_HCA-3\_ibdr-0,mlx- 5\_0,1 or ibdr-0,mlx5\_0,1.

Via In-Band: lid-.

For example:

```
/dev/mst/CA_MT4099_mft_HCA-1_lid-0x0002 or simply "lid-2" "
```

The 'mst ib add' command adds devices in the format:

- For adapters:
- For switches:

```
CA_<device id >_<ib node description>_lid-<lid number>
```

```
SW_<device id >_lid-<lid number>
```

See Step 3 in Remote Access to NVIDIA Devices for instructions on how to obtain the device LID.

## Via PCI user level:

For example, if you run lspci -d 15b3: NVIDIA devices and PCI Device IDs will be displayed.

```
# /sbin/lspci -d 15b3: 02 : 00.0 Ethernet controller: Mellanox Technologies Unknown device 6368 (rev a0)
```

## Compilation and Installation

Download the relevant MFT package for your OS from the MFT webpage and continue as described in table below according your OS.

| OS       | Install                                                                                                                                                                                                                                                                                                                            | Uninstall                                                                           |
|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------|
| Linu x   | 1. Untar the downloaded package 2. Allow packaging of bins to a self-executing le. 3. Run 'install.sh' For OEM only: 'install.sh --oem' 4. Start the mst driver by running: mst start NOTE : It is possible to customize some installation parameters (such as the target installation path). Run 'install.sh --help' for details. | Uninstall MFT on Linux by running the following command: mft_uninstall.sh           |
| Wind ows | The installation is EXE based: 1. Double click the EXE le and follow the instructions presented by the installation wizard.                                                                                                                                                                                                        | 1. Go to Add or remove programs. 2. Remove WinMFT64 depending on the platform type. |
| Free BSD | 1. Untar the downloaded package. 2. Run 'install.sh'                                                                                                                                                                                                                                                                               | Uninstall MFT on FreeBSD, run the following command: mft_uninstall.sh               |
| VMw are  | 1. Install the package. Run: # esxcli software vib install -v <MST Vib> # esxcli software vib install -v <MFT Vib>                                                                                                                                                                                                                 | 1. Uninstall the package. Run: # esxcli software vib remove -n mft                  |

| OS   | Install                                                                                                                                | Uninstall                                                                                                                                  |
|------|----------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------|
|      | NOTE : For VIBs installation examples, please see below. 2. Reboot system. 3. Start the mst driver. Run: # /opt/mellanox/bin/mst start | 2. Uninstall the mst: • VMKlinux: # esxcli software vib remove -n net-mft • Native: # esxcli software vib remove -n nmst 3. Reboot system. |

## Example (VIBs installation):

VMK:

```
esxcli software vib install -v /tmp/net-mst_4. 6.0 . 22 -1OEM. 600.0 . 0.2295424 .vib esxcli software vib install -v /tmp/mft4.6 . 0.22 -10EM600.0 . 0.2295424 .x86_64.vib
```

Native:

```
esxcli software vib install -v /tmp/nmst4.6 . 0.22 -1OEM. 600.0 . 0.2295424 .x86_64.vib esxcli software vib install -v /tmp/mft4.6 . 0.22
```

```
-10EM600.0 . 0.2295424 .x86_64.vib
```

## Firmware Generation, Conguration, and Update Tools

This chapter contains the following sections:

- mst Service

- MFT Conguration
- mlxfwmanager - Firmware Update and Query Tool
- mlxarchive - Binary Files Compression Tool
- mlxcong - Changing Device Conguration Tool
- int - Firmware Burning Tool
- mlxburn - Firmware Image Generator and Burner
- mlxfwreset - Loading Firmware on 5th Generation Devices Tool
- mlxphyburn - Burning Tool for Externally Managed PHY
- mlx\_fpga - Burning and Debugging Tool for NVIDIA Devices with FPGA
- cpldupdate - Tool for Programming On-Board CPLDs on NVIDIA Devices
- mstcongestion - Tool for Setting Congestion Mode and Action
- mlxprivhost - NIC Conguration by the Host Restriction Tool (Zero Trust Mode)
- mlxtokengenerator - Token Creation Tool
- mlxdpa - DPA Applications Sign Tool
- mlxcableimgen - Cable Firmware Image Wrapper Generation Tool

## mst Service

This section contains:

- Linux
- Running mst in an Environment without a Kernel
- Windows
- FreeBSD
- VMware ESXi

## Linux

This script is used to start mst service and to stop it. It is also used in other operations with NVIDIA devices, such as in resetting or enabling remote access.

## mst Synopsis - Linux

```
mst <command> [switches]
```

mst Commands and Switches Description - Linux

| mst start [-- with_msix] [-- with_unknown] [-- with_i2cdev] [-- with_lpcdev] [-- with_fpga] [-- with_fpga_fw_acc ess   | Create special les that represent NVIDIA devices in directory /dev/mst. Load appropriate kernel modules and saves PCI conguration headers in directory /var/mst_pci. After successfully completion of this command the MST driver is ready to work. You can congure the start command by editing the conguration le: /etc/mft/mst.conf, for example you can rename you devices. Options: --with_msix: Create the msix device. --with_unknown: Do not check if the device ID is supported. --with_i2cdev: Create Embedded I2C master --with_fpga: Create MST device for the attached FPGA card (Access via Driver) --with_fpga_fw_access: Create an extended MST device for   |
|------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| mst stop [--force]                                                                                                     | Stop the MST driver service, remove all special les/ directories and unload kernel modules. Options: --force: Force try to stop mst driver even if it's in use.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| mst restart [-- with_msix] [-- with_unknown] [-- with_i2cdev] [-- with_lpcdev] [--                                     | Just like "mst stop" followed by "mst start [--with_msix] [-- with_unknown] [--with_i2cdev] [--with_lpcdev] [-- with_fpga] [-- with_fpga_fw_access]"                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                         |

| with_fpga] [-- with_fpga_fw_acc ess]                 |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
|------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| mst server start [port-p <port> [-s <passphrase>]    | Start mst MST server to allow incoming connection. The default port is 23108. Use the '-s' ag to dene the passphrase used by the server. If no passphrase is provided, a random one will be generated.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                   |
| mst server stop                                      | Stop the mst server.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| mst remote add <hostname>[:port] [-s <passphrase>]   | Establish a connection with a specied host on a specied port. The default port is 23108. Add devices on a remote peer to a local devices list. <hostname> may be the host name as well as an IP address. Use the '-s' ag to provide the host's passphrase. If no passphrase is provided, you will be prompted to insert one.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| mst remote del <hostname>[:port]                     | Remove all remote devices on specied hostname. <hostname>[:port] should be specied exactly as in the "mst remote add" command.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
| mst ib add [OPTIONS] [local_hca_id] [local_hca_port] | Add devices found in the IB fabric for inband access. Requires OFED installation and an active IB link. If local_hca_id and local_hca_port are given, the IB subnet connected to the given port is scanned. Otherwise, the default subnet is scanned. Options: --discover-tool <discover-tool>: The tool that is used to discover the fabric. Supported tools: ibnetdiscover, ibdiagnet. default: ibdiagnet --add-non-mlnx: Add non NVIDIA nodes. --topo-le <topology-le>: A prepared topology le which describes the fabric. For ibnetdiscover: provide an output of the tool. For ibdiagnet: provide LST le that ibdiagnet generates. --use-ibdr: Access by direct route MADs. Available only when using ibnetdiscover tool, for SwitchX and ConnectIB devices. NOTE: If a topology le is specied, device are taken from it. Otherwise, a discover tool is run to discover the fabric. |
| mst ib del                                           | Remove all inband devices.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |

| mst cable add [OPTIONS] [params]   | Add the cables that are connected to 5th generation devices. There is an option to add the cables found in the IB fabric for Cable Info access, requires WinOF-2 installation and active IB links. If local_hca_id and local_hca_port are given, the IB subnet connected to the given port is scanned. Otherwise, all the devices will be scanned. Options: --with_ib: Add the inband cables in addition to the local PCI devices. params: [local_hca_id] [local_hca_port]   |
|------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| mst cable del                      | Remove all cable devices.                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| mst status                         | Print current status of NVIDIA devices Options: -v run with high verbosity level (print more info on each device)                                                                                                                                                                                                                                                                                                                                                            |
| mst save                           | Save PCI conguration headers in directory /var/mst_pci.                                                                                                                                                                                                                                                                                                                                                                                                                      |
| mst load                           | Load PCI conguration headers from directory /var/mst_pci.                                                                                                                                                                                                                                                                                                                                                                                                                    |
| mst version                        | Print the version info                                                                                                                                                                                                                                                                                                                                                                                                                                                       |

## Using mst.conf File in Linux

Edit the /etc/mft/mst.conf conguration le to congure the start operation in Linux (only).

The conguration le consists of lines of rules. Every line will be a rule for mst start. It must be valid, and the rules should be unique. There should also be no duplication of new names and/or serials.

The rule general format is the following:

$OPCODE $PARAMS

mst start Supported OPCODES

| OPCO DE   | Denition            | Description                                                                                                                |
|-----------|---------------------|----------------------------------------------------------------------------------------------------------------------------|
| RENA ME   | renames mst devices | Rule format: RENAME $TYPE $NEW_NAME $ID Supported types: # MTUSB (where $ID is the iSerial) Example: RENAME USB my 0x2A4C. |

| OPCO DE   | Denition   | Description                                                                                                                 |
|-----------|------------|-----------------------------------------------------------------------------------------------------------------------------|
|           |            | Eect: MTUSB with serial 0x2A4C will be renamed to /dev/mst/mymtusb-1 (always mtusb-1 will be concatenated to the new name). |

## Examples of mst Usage - Linux

To start the mst driver service:

```
# mst start Starting MST (Mellanox Software Tools) driver set Loading MST PCI module - Success Loading MST PCI configuration module - Success Create devices MTUSB1 USB to I2C Bridge - Success
```

To stop the service:

```
Success# mst stop Stopping MST (Mellanox Software Tools) driver set Unloading MST PCI module - Success
```

To print the current status of NVIDIA devices:

```
# mst status MST modules: ------------MST PCI module loaded MST PCI configuration module loaded MST devices:
```

------------

```
/dev/mst/mt4099_pciconf0             - PCI configuration cycles access. domain:bus:dev.fn= 0000 :0b: 00.0 addr.reg= 88 data.reg= 92 Chip revision is: 01 /dev/mst/mt4099_pci_cr0              - PCI direct access. domain:bus:dev.fn= 0000 :0b: 00.0 bar= 0xd2600000 size= 0x100000 Chip revision is: 01 /dev/mst/mtusb1 - USB to I2C adapter as I2C master iSerial = 0x1683
```

To show the devices status with detailed information

| # mst status -v PCI devices: DEVICE_TYPE                   | MST                                              | PCI       | RDMA   |
|------------------------------------------------------------|--------------------------------------------------|-----------|--------|
| NET NUMA ConnectX4(rev: 0 ) net-ib2 - 1                    | /dev/mst/mt4115_pciconf0                         | 08 : 00.0 | mlx5_0 |
| ConnectX4(rev: 0 ) net-ib3 - 1                             | /dev/mst/mt4115_pciconf0. 1                      | 08 : 00.1 | mlx5_1 |
| ConnectIB(rev: 0 ) net-ib4,                                | /dev/mst/mt4113_pciconf0                         | 0b: 00.0  | mlx5_2 |
| net-ib5 - 1 ConnectX3(rev: 1 ) ConnectX3(rev: 1 ) net-ib0, | /dev/mst/mt4099_pciconf0 /dev/mst/mt4099_pci_cr0 | 0e: 00.0  | mlx4_0 |
| net-ib1 - 1 I2C devices:                                   |                                                  |           |        |

```
-------------------MST                Serial /dev/mst/mtusb1 0x1B5C
```

In case the device has Function Per Port (FPP) enabled on it, a new device will appear in the `mst status -v` output with information about the second physical function. Example:

| DEVICE_TYPE                    | MST                         | PCI       | RDMA   |
|--------------------------------|-----------------------------|-----------|--------|
| NET NUMA ConnectX4(rev: 0 )    | /dev/mst/mt4115_pciconf0    | 07 : 00.0 | mlx5_4 |
| ConnectX4(rev: 0 ) net-ib5 - 1 | /dev/mst/mt4115_pciconf0. 1 | 07 : 00.1 | mlx5_5 |

## Running mst in an Environment without a Kernel

mst can work even without kernel module being installed on the machine or if the kernel is down. In this case, the devices' names will be the PCI address of the devices.

## Example:

```
> mst status MST modules: ------------MST PCI module is not loaded MST PCI configuration module is not loaded PCI Devices: ------------05 : 00.0 08 : 00.0
```

```
82 : 00.0 > mst status -v MST modules: ------------MST PCI module is not loaded MST PCI configuration module is not loaded PCI devices: ------------DEVICE_TYPE         MST  PCI       RDMA    NET NUMA ConnectX3Pro(rev: 0 ) NA 05 : 00.0 mlx4_0  net-ib0,net-ib1 ConnectX4(rev: 0 )    NA 08 : 00.0 mlx5_0  net-ib2 ConnectX4(rev: 0 )    NA 08 : 00.1 mlx5_1  net-ib3 ConnectIB(rev: 0 )    NA 82 : 00.0 mlx5_2  net-ib4,net-ib5
```

## Note

The MST interface will be NA in mst status -v[v] output.

Run commands with these devices:

```
> flint -d 08 : 00.0 q Image type:          FS3 FW Version: 12.16 . 0048 FW Release Date: 14.3 . 2016 Description:         UID                 GuidsNumber Base GUID:           7cfe90030029205e 4 Base MAC:            00007cfe9029205e 4
```

Image VSD:

Device VSD:

PSID:                MT\_2190110032

## Windows

## mst Synopsis - Windows

mst status [-v] | help | server &lt;start|stop&gt; | ib &lt;add|del&gt; | version | remote &lt;add|del&gt; &lt;hostname&gt;

## mst Commands and Switches Description - Windows

<!-- image -->

## Note

There are no mst start or stop operations in Windows.

| mst server start [port]                            | Start mst server to allow incoming connection. Default port is 23108.                                                                                                                                                                                                                                                                                                                      |
|----------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| mst server stop                                    | Stop mst server.                                                                                                                                                                                                                                                                                                                                                                           |
| mst remote add <hostname>:[port] [-s <passphrase>] | Establish a connection with a specied host on a specied port (the default port is 23108). Add devices on a remote peer to a local devices list. <hostname> may be host name as well as an IP address Use the '-s' ag to provide the host's passphrase. If no passphrase is provided, you will be prompted to insert one. Note: [-s ] is applicable when the host server OS is not windows. |
| mst remote del <hostname>[:port]                   | Remove all remote devices on a specied hostname <hostname>:<port> should be specied exactly as in the "mst remote add" command.                                                                                                                                                                                                                                                            |
| mst ib del                                         | Remove all inband devices.                                                                                                                                                                                                                                                                                                                                                                 |

| mst cable add [OPTIONS] [params]                              | Add the cables that are connected to 5th generation devices. There are an option to add the cables found in the IB fabric for Cable Info access, requires OFED installation and active IB links. If local_hca_id and local_hca_port are given, the IB subnet connected to the given port is scanned. Otherwise, all the devices will be scanned. OPTIONS: --with_ib: Add the inband cables in addition to the local PCI devices. params: [local_hca_id] [local_hca_port]                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
|---------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| mst cable del                                                 | Remove all cable devices.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
| mst status                                                    | Print current status of NVIDIA devices.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| mst version                                                   | Print the version info.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| mst ib add [OPTIONS] [local_hca_id] [local_hca_port] [lst-le] | Add devices found in the IB fabric for inband access. Requires MLNX_WinOF installation and an active IB link. If local_hca_id and local_hca_port are given, the IB subnet connected to the given port is scanned. Otherwise, the default subnet is scanned. If an lst-le is specied, devices are taken from this le. Otherwise, ibnetdiscover tool is run to discover the fabric. Options: --discover-tool <discover-tool>: The tool used to discover the fabric. Supported tools: ibnetdiscover, ibdiagnet. default: ibnetdiscover NOTE: The discover tool argument is intended only for parsing purposes, thus you need to specify an lst-le with it. --add-non-mlnx: Add non NVIDIA nodes. --use-ibdr: Access by direct route MADs. Available only when using ibnetdiscover tool, for SwitchX and ConnectIB devices. --no-format-check: Do not check the format of the given local_hca_id. The expected format of the local_hca_id is: ibv_device[0-9]+. --topo-le <topology-le>: A prepared topology le which describes the fabric. For ibnetdiscover: provide an output of the tool. For ibdiagnet: provide and lst-le that ibdiagnet generates. |

|          | NOTE: If a topology le is specied, the devices are taken from it. Otherwise, a discover tool is run to discover the fabric.   |
|----------|-------------------------------------------------------------------------------------------------------------------------------|
| mst help | Print this help information.                                                                                                  |

## Examples of mst Usage - Windows

To print the current status of NVIDIA devices:

```
# mst status MST devices: ------------mt4115_pciconf0 mtusb1 mtusb2
```

To show the devices status with detailed information:

```
# mst status -v MST devices: ------------mt4115_pciconf0   bus:dev.fn= 13 : 00.0 mt4115_pciconf0. 1 bus:dev.fn= 13 : 00.1 mtusb1 iSerial= 0x1ccc mtusb2 iSerial= 0x1cd5
```

## FreeBSD

## mst Synopsis - FreeBSD

```
mst <command> [switches]
```

## Commands and Switches Description - FreeBSD

<!-- image -->

## Note

There are no mst start or stop operations in FreeBSD.

| mst status              | Print current status of NVIDIA devices.                               |
|-------------------------|-----------------------------------------------------------------------|
| mst help                | Print this help information.                                          |
| mst version             | Print mst version information.                                        |
| mst server start [port] | Start mst server to allow incoming connection. Default port is 23108. |
| mst server stop         | Stop mst server.                                                      |
| mst cable add           | Add the cables that are connected to the device                       |
| mst cable del           | Delete the added cables                                               |

## Examples of mst Usage - FreeBSD

To print the current status of NVIDIA devices:

```
VMwareMST devices: ------------pci0: 3 : 0 : 0 - MT27500 Family [ConnectX3 ]
```

## Note

The mst status output is taken from parsing the `pciconf` output.

To show the devices status with detailed information:

```
# mst status -v PCI devices: ------------DEVICE_TYPE          MST  PCI         RDMA      NET       NUMA ConnectX4LX(rev: 0 )        pci0: 2 : 0 : 0 02 : 00.0 mlx5_0 ConnectX4LX(rev: 0 )        pci0: 2 : 0 : 1 02 : 00.1 mlx5_1 ConnectX4(rev: 0 )          pci0: 3 : 0 : 0 03 : 00.0 mlx5_2
```

## VMware ESXi

## mst Synopsis - VMware

```
mst <command> [switches]
```

## Commands and Switches Description - VMwareMST

| mst start   | Create special les that represent NVIDIA devices in directory/dev. Load appropriate modules. After successfully completing this command, the mst driver will be ready to work.   |
|-------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| mst stop    | Stop NVIDIA mst driver service and unload the kernel modules.                                                                                                                    |
| mst restart | "mst stop" followed by "mst start"                                                                                                                                               |

| mst server start [- p&#124;--port portport] [-s <passphrase>]   | Start the MST server to allow incoming connection. The default port is 23108. Use the '-s' ag to dene the passphrase used by the server. If no passphrase is provided, a random one will be generated.   |
|-----------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| mst server stop                                                 | Stop the mst server.                                                                                                                                                                                     |
| mst status                                                      | Print current status of NVIDIA devices Options: -v run with a high verbosity level (print more info on each device)                                                                                      |
| mst version                                                     | Print the version info                                                                                                                                                                                   |

## Examples of mst Usage - VMware

To print the current status of NVIDIA devices:

Native

```
# /opt/mellanox/bin/mst status MST devices: ------------mt4099_pciconf0 mt4099_pci_cr0
```

VMK Linux

```
# /opt/mellanox/bin/mst status MST devices: /dev/mt4099_pciconf0 /dev/mt4099_pci_cr0
```

To show the devices status with detailed information:

```
# /opt/mellanox/bin/mst status -vv
```

| PCI devices: DEVICE_TYPE                                     | MST                                                          | PCI       | RDMA   | NET   |
|--------------------------------------------------------------|--------------------------------------------------------------|-----------|--------|-------|
| NUMA                                                         |                                                              |           |        |       |
| ConnectX4(rev: 0 ) vmnic4                                    | mt4115_pciconf0                                              | 03 : 00.0 |        | net-  |
| ConnectX4(rev: 0 ) vmnic5                                    | mt4115_pciconf0. 1                                           | 03 : 00.1 |        | net-  |
| ConnectX3Pro(rev: 0 ) vmnic1,netvmnic1000102                 | mt4103_pci_cr0                                               | 05 : 00.0 |        | net-  |
| ConnectX3Pro(rev: 0 ) mt4103_pciconf0 vmnic1,netvmnic1000102 | ConnectX3Pro(rev: 0 ) mt4103_pciconf0 vmnic1,netvmnic1000102 | 05 : 00.0 |        | net-  |

For further information on In-Band and Remote Access, please refer to In-Band Access to Multiple IB Subnets, Accessing Remote InniBand Device by Direct Route MADs, and Remote Access to Device by Sockets.

## MFT Conguration

MFT conguration le resides in /etc/mft/mft.conf . It includes a list of denes and their values in the following syntax: &lt;DEF&gt; = &lt;value&gt;.

<!-- image -->

## Note

This capability is available in Linux only.

## MKey Conguration

In order to use the mft tools when the MKEY is congured, please edit the /etc/mft.conf le as shown below:

- mkey\_enable=yes (default: no)

- sm\_cong\_dir= (if empty, the SM cong directory will be: /var/cache/opensm/ )
- sm\_conf\_le\_path=&lt;opensm conguration le full path&gt; (default /etc/opensm/opensm.conf )

## mlxfwmanager - Firmware Update and Query Tool

The mlxfwmanager is a rmware update and query utility which scans the system for available NVIDIA devices (only mst PCI devices) and performs the necessary rmware updates.

For further information on rmware update, please refer to Booting HCA Device in Livesh Mode.

<!-- image -->

## Note

The examples throughout the document use pci 'bus.dev.fn' format. However, all the examples are inter-changeable with the mlxfwmanager -d /dev/mst/&lt;device&gt; format.

## mlxfwmanager Synopsis

```
# [-d|--dev DeviceName] [-h|--help] [-v|--version] [--query] [-query-format Format] [-u|--update] [-i|--image-file FileName] [D|--image-dir DirectoryName] [-f|--force] [-y|--yes] [--no] [-clear-semaphore] [--exe-rel-path] [-l|--list-content] [--archivenames] [--nofs] [--log] [-L|--log-file LogFileName] [--noprogress] [-o|--outfile OutputFileName] [--online] [--online query-psid PSIDs] [--key key] [--download DirectoryName] [-downloaddefault ] [--get-downloadopt OPT] [--download-device
```

```
Device] [--download-os OS] [--download-type Type] [--ssl-
```

```
certificate Certificate] [--no_fw_ctrl]
```

## where:

| -d&#124;--dev DeviceName          | Perform operation for specied mst device(s). Run 'mst status' command to list the available devices. Multiple devices can be specied delimited by semicolons. A device list containing semicolons must be quoted.                    |
|-----------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| -h&#124;--help                    | Show this message and exit.                                                                                                                                                                                                          |
| -v&#124;--version                 | Show the executable version and exit.                                                                                                                                                                                                |
| --query                           | Query device(s) info                                                                                                                                                                                                                 |
| --query-format Format             | (Query&#124;Onlinequery)outputformat,XML&#124;Text-defaultText                                                                                                                                                                       |
| -u&#124;--update                  | Update rmware image(s) on the device(s).                                                                                                                                                                                             |
| -i&#124;--image-le FileName       | Specied image le to use.                                                                                                                                                                                                             |
| -D&#124;--image-dir DirectoryName | Specied directory instead of default to locate image les.                                                                                                                                                                            |
| -f&#124;--force                   | Force image update                                                                                                                                                                                                                   |
| -y&#124;--yes                     | Answer is yes in prompts                                                                                                                                                                                                             |
| --no                              | Answer is no in prompts                                                                                                                                                                                                              |
| --clear-semaphore                 | Force clear the ash semaphore on the device, No command is allowed when this ag is used. NOTE: May result in system instability or ash corruption if the device or another application is currently using the ash. Exercise caution. |
| --exe-rel-path                    | Use paths relative to the location of the executable                                                                                                                                                                                 |
| -l&#124;--list-content            | List le/Directory content, used with --image-dir and --image- le ags                                                                                                                                                                 |
| --archive-names                   | Display archive names in listing                                                                                                                                                                                                     |
| --nofs                            | Burn image in a non failsafe manner                                                                                                                                                                                                  |
| --log                             | Create log le                                                                                                                                                                                                                        |
| -L&#124;--log-le LogFileName      | Use specied log le                                                                                                                                                                                                                   |
| --no_fw_ctrl                      | Do not use rmware Ctrl update                                                                                                                                                                                                        |

| --no-progress                  | Do not show progress                                                                                       |
|--------------------------------|------------------------------------------------------------------------------------------------------------|
| -o&#124;--outle OutputFileName | Write to specied output le                                                                                 |
| --online                       | Fetch required FW images online from NVIDIA server                                                         |
| --online-query-psid PSIDs      | Query FW info, PSID(s) are comma separated                                                                 |
| --key key                      | Key for custom download/update                                                                             |
| --download DirectoryName       | Download les from server to a specied directory                                                            |
| --download-default             | Use Default values for download                                                                            |
| --get-download-opt OPT         | Get download options for OS or Device Options are: OS, Device                                              |
| --download-device Device       | Use '--get-download-opt Device' option to view available devices for device specic downloads               |
| --download-os OS               | Only for self_extractor download: Use '--get-download-opt OS' option to view available OS for sfx download |
| --download-type Type           | MFA &#124; self_extractor - default All                                                                    |
| --ssl-certicate Certicate      | SSL certicate for secure connection                                                                        |

## Querying the Device

To query a specic device, use the following command line:

```
# mlxfwmanager -d <device> --query
```

To query all the devices on the machine, use the following command line:

```
# mlxfwmanager --query
```

Examples:

Query the device.

```
mlxfwmanager -d 09 : 00.0 --query Querying Mellanox devices firmware ... Device # 1 : ----------Device Type:     ConnectX3 Part Number:     MCX354A-FCA_A2-A4 Description:     ConnectX3 VPI adapter card; dual-port QSFP; FDR IB (56Gb/s) and 40GigE; PCIe3. 0 x8 8GT/s; RoHS R6 PSID:            MT_1020120019 PCI Device Name: 0000 : 09 : 00.0 Port1 GUID:      0002c9000100d051 Port2 MAC:       0002c9000002 Versions:        Current      Available FW 2.31 . 5050 2.32 . 5000 Status: Update required ---------Found 1 device(s) requiring firmware update. Please use -u flag to perform the update.
```

Query all the devices.

```
Querying Mellanox devices firmware ... Device # 1 : ----------Device Type:     ConnectIB Part Number:     MCB192A-FCA_A1 Description:     Connect-IB Host Channel Adapter; single-port QSFP; FDR 56Gb/s; PCIe2. 0 x16; RoHS R6 PSID:            MT_1220110030
```

PCI Device Name: /dev/mst/mt4113\_pciconf0

Port1 GUID:      0002c903002ef500

Port2 GUID:      0002c903002ef501

Versions:        Current         Available

FW

2.11 . 1258

10.10 . 4000

Status: Update required

Device # 2 :

----------

Device Type:     ConnectX3

Part Number:     MCX354A-FCA\_A2-A4

Description:     ConnectX-

3 VPI adapter card; dual-port QSFP; FDR

IB (56Gb/s) and 40GigE; PCIe3.

0 x8 8GT/s; RoHS R6

PSID:            MT\_1020120019

PCI Device Name: /dev/mst/mt4099\_pci\_cr0

Port1 GUID:      0002c9000100d051

Port2 MAC:       0002c9000002

Versions:        Current        Available

FW

2.31 . 5050

2.32 . 5000

Status: Update required

---------

Found 2 device(s) requiring firmware update. Please use -u flag to perform the update.

## Query XML:

```
mlxfwmanager --query --query-format XML <Devices> <Device pciName= "/dev/mst/mt4099_pci_cr0" type= "ConnectX3" psid= "MT_1200111023" partNumber= "MCX354A-FCA_A2-A4" > <Versions> <FW current= "2.1.0065" available= "2.32.5000" /> </Versions> <MACs port1= "02c90abcdef0" port2= "02c90abcdef1" />
```

```
<Status> update required </Status> <Description> ConnectX3 VPI adapter card; dual-port QSFP; FDR IB (56Gb/s) and 40GigE; PCIe3. 0 x8 8GT/s; RoHS R6 </Description> </Device> <Device pciName= "/dev/mst/mt4113_pciconf0" type= "ConnectIB" psid= "MT_1220110030" partNumber= "MCB192A-FCA_A1" > <Versions> <FW current= "2.11.1258" available= "10.10.4000" /> </Versions> <GUIDs port1= "0002c903002ef500" /> <MACs port1= "0002c903002ef501" /> <Status> update required </Status> <Description> Connect-IB Host Channel Adapter; single-port QSFP; FDR 56Gb/s; PCIe2. 0 x16; RoHS R6 </Description> </Device> </Devices>
```

## Archived Images Content

Supports listing the contents of images archive.

- When running this command, the tool will list all rmware images within this PLDM package for each image it displays.

Usage:

```
mlxfwmanager -i <pldm-path> --list-content
```

- When running this command, the tool will list all rmware images within this mfa package.

Usage:

```
mlxfwmanager -i <mfa-file> --list-content
```

For each image, it displays the following: PSID, Part Number, rmware version, and device description.

## Updating the Device

To update a device on the machine, use the following command line: (Note: If only PXE rom needs update, please add -f to the command line.)

```
# mlxfwmanager -u -d <device> -i <existingMFAFile>
```

## Example:

```
mlxfwmanager -u -d 0000 : 09 : 00.0 -i fw-ConnectX3-rel2.32 . 5000 .mfa Querying Mellanox devices firmware ... Device # 1 : ----------Device Type:     ConnectX3 Part Number:     MCX354A-FCA_A2-A4 Description:     ConnectX3 VPI adapter card; dual-port QSFP; FDR IB (56Gb/s) and 40GigE; PCIe3. 0 x8 8GT/s; RoHS R6 PSID:            MT_1020120019 PCI Device Name: 0000 : 09 : 00.0 Port1 GUID:      0002c9000100d051 Port2 MAC:       0002c9000002 Versions:        Current      Available FW 2.31 . 5050 2.32 . 5000 Status: Update required ---------
```

## Updating the Device Online

To update the device online on the machine from website, use the following command line:

```
mlxfwmanager --online -u -d <device>
```

Example:

```
mlxfwmanager --online -u -d 0000 : 09 : 00.0 -y Querying Mellanox devices firmware ... Device # 1 : ----------Device Type:      ConnectX3Pro Part Number:      MCX354A-FCC_Ax Description:      ConnectX3 Pro VPI adapter card; dual-port QSFP; FDR IB (56Gb/s) and 40GigE;PCIe3. 0 x8 8GT/s;RoHS R6 PSID:             MT_1090111019 PCI Device Name: 0000 : 09 : 00.0 Port1 GUID:       0002c90300e955e1 Port2 GUID:       0002c90300e955e2 Versions:         Current        Available FW 2.32 . 5506 2.33 . 5000 PXE 3.4 . 0460 3.4 . 0460 Status: Update required ---------Found 1 device(s) requiring firmware update... Device # 1 Release notes: ------------------------Version 2.33 . 5000 contains the following features/bug fixes: 1 - Virtual QoS support.
```

```
2 - RX buffer optimizations for DSCP mode. 3 - SMBUS ARP support. 4 - RDMA Retransmission optimization. 5 - NVCONFIG: UAR BAR change support. 6 - Sideband connectivity improvements (IPMI,NCSI). For full list of features and bug fixes please see full release notes at: ConnectX3: http: //www.mellanox.com/pdf/firmware/ConnectX3-FW-2_33_5000-release_notes.pdf ConnectX3Pro: http: //www.mellanox.com/pdf/firmware/ConnectX3Pro-FW-2_33_5000-release_notes.pdf ------------------------Please wait while downloading MFA(s) 100 % Device # 1 : Updating FW ... Done Restart needed for updates to take effect.
```

## Downloading Firmware Images and Firmware Update Packages

To download rmware images/rmware update packages, use the following command line:

```
mlxfwmanager --download <DownloadDir> --download-device <DeviceType> --download-os <OS> --download-type <DownloadType>
```

To get the list of the supported devices or OSes, use the ag "--get-download-opt OPT"

```
mlxfwmanager --get-download-opt OS esxi_6_5_native esxi_6_native fbsd10_64 linux linux_arm64 linux_ppc64
```

```
linux_ppc64le linux_x64 windows windows_x64 mlxfwmanager --get-download-opt Device All
```

Examples:

Downloading Firmware Images/Firmware Update Packages:

```
mlxfwmanager --download /tmp/DownloadDir --download-device All -download-os All --download-type self_extractor ------ Files To Be Downloaded -----All : -----<Files>: 0 - linux_x64/mlxup 1 - windows/mlxup.exe 2 - esxi_6_native/mlxup 3 - windows_x64/mlxup.exe 4 - linux_ppc64/mlxup 5 - linux_arm64/mlxup 6 - linux_ppc64le/mlxup 7 - linux/mlxup 8 - fbsd10_64/mlxup 9 - esxi_6_5_native/mlxup <Release Notes>: For more details, please refer to the following FW release notes: 1 - ConnectX3 ( 2.42 . 5000 ): http: //www.mellanox.com/pdf/firmware/ConnectX3-FW-2_42_5000-release_notes.pdf
```

```
2 - ConnectX3Pro ( 2.42 . 5000 ): http: //www.mellanox.com/pdf/firmware/ConnectX3-Pro-FW-2_42_5000-release_notes.pdf 3 - Connect-IB ( 10.16 . 1200 ): http: //www.mellanox.com/pdf/firmware/ConnectIBFW-10_16_1200-release_notes.pdf 4 - ConnectX4 ( 12.28 . 2008 ): https: //docs.mellanox.com/display/ConnectX4Firmwarev12282006 5 - ConnectX4Lx ( 14.30 . 1004 ): https: //docs.mellanox.com/display/ConnectX6LxFirmwarev14301004 6 - ConnectX5 ( 16.30 . 1004 ): https: //docs.mellanox.com/display/ConnectX5Firmwarev16301004 7 - ConnectX6 ( 20.30 . 1004 ): https: //docs.mellanox.com/display/ConnectX6Firmwarev20301004 8 - ConnectX6Dx ( 22.30 . 1004 ): https: //docs.mellanox.com/display/ConnectX6DxFirmwarev22301004 9 - ConnectX6Lx ( 26.30 . 1004 ): https: //docs.mellanox.com/display/ConnectX6LxFirmwarev26301004 10 - BlueField ( 18.30 . 1004 ): N/A 11 - BlueField2 ( 24.30 . 1004 ): N/A Perform Download? [y/N]: y Please wait while downloading Files to : '/tmp/DownloadDir' 0 - linux_x64/mlxup : Done 1 - windows/mlxup.exe : Done 2 - esxi_6_native/mlxup : Done 3 - windows_x64/mlxup.exe : Done 4 - linux_ppc64/mlxup : Done 5 - linux_arm64/mlxup : Done 6 - linux_ppc64le/mlxup : Done 7 - linux/mlxup : Done 8 - fbsd10_64/mlxup : Done 9 - esxi_6_5_native/mlxup : Done Downloading file(s) to : '/tmp/DownloadDir' is done successfully
```

Downloading rmware images/rmware update packages using custom key:

```
mlxfwmanager --download /tmp/DownloadDir --download-device All -download-os All --download-type All --key last_release ------ Files To Be Downloaded -----All : -----<Files>: 0 - Mellanox_Firmware_20210407.mfa 1 - linux_x64/mlxup 2 - windows/mlxup.exe 3 - esxi_6_native/mlxup 4 - windows_x64/mlxup.exe 5 - linux_ppc64/mlxup 6 - linux_arm64/mlxup 7 - linux_ppc64le/mlxup 8 - linux/mlxup 9 - fbsd10_64/mlxup 10 - esxi_6_5_native/mlxup <Release Notes>: For more details, please refer to the following FW release notes: For more details, please refer to the following FW release notes: 1 - ConnectX3 ( 2.42 . 5000 ): http: //www.mellanox.com/pdf/firmware/ConnectX3-FW-2_42_5000-release_notes.pdf 2 - ConnectX3Pro ( 2.42 . 5000 ): http: //www.mellanox.com/pdf/firmware/ConnectX3-Pro-FW-2_42_5000-release_notes.pdf 3 - Connect-IB ( 10.16 . 1200 ): http: //www.mellanox.com/pdf/firmware/ConnectIBFW-10_16_1200-release_notes.pdf 4 - ConnectX4 ( 12.28 . 2008 ): https: //docs.mellanox.com/display/ConnectX4Firmwarev12282006
```

```
5 - ConnectX4Lx ( 14.30 . 1004 ): https: //docs.mellanox.com/display/ConnectX6LxFirmwarev14301004 6 - ConnectX5 ( 16.30 . 1004 ): https: //docs.mellanox.com/display/ConnectX5Firmwarev16301004 7 - ConnectX6 ( 20.30 . 1004 ): https: //docs.mellanox.com/display/ConnectX6Firmwarev20301004 8 - ConnectX6Dx ( 22.30 . 1004 ): https: //docs.mellanox.com/display/ConnectX6DxFirmwarev22301004 9 - ConnectX6Lx ( 26.30 . 1004 ): https: //docs.mellanox.com/display/ConnectX6LxFirmwarev26301004 10 - BlueField ( 18.30 . 1004 ): N/A 11 - BlueField2 ( 24.30 . 1004 ): N/A Perform Download? [y/N]: y Please wait while downloading Files to : '/tmp/DownloadDir' 0 - Mellanox_Firmware_20210407.mfa : Done 1 - linux_x64/mlxup : Done 2 - windows/mlxup.exe : Done 3 - esxi_6_native/mlxup : Done 4 - windows_x64/mlxup.exe : Done 5 - linux_ppc64/mlxup : Done 6 - linux_arm64/mlxup : Done 7 - linux_ppc64le/mlxup : Done 8 - linux/mlxup : Done 9 - fbsd10_64/mlxup : Done 10 - esxi_6_5_native/mlxup : Done Downloading file(s) to : '/tmp/DownloadDir' is done successfully
```

## UPMF

Update Package for NVIDIA Firmware (UPMF) is a new method used to distribute rmware to end users. Instead of providing multiple binary les (one for each board type) and burning them using the int tool, the UPMF method requires only a single standalone le.

The UPMF is a self-extracting executable that contains a set of rmware binary images, and the mlxfwmanager rmware update tool.

UPMF provides:

- Single le per rmware release
- Simple 'one click' rmware update
- Compact size (achieved by ecient compression of the rmware images)
- No installation required

When executed, the UPMF:

- Extracts its content into a temporary location
- Scans the locally installed NVIDIA devices rmware versions
- Performs rmware updates if needed
- Cleans up temporary les

## UPMF Generation Flow

The mlx\_fwsfx\_gen tool is used for OEMs that wish to create their own UPMFs that contain their own customized rmware images.

To install the mlx\_fwsfx\_gen tool, the installation script should be run with the "--oem" command line option.

## mlx\_fwsfx\_gen Usage

This tool packs the rmware images provided in the input directory and the mlxfwmanager update tool into a single standalone self-extracting executable.

The UPMF generation is supported on Linux and Windows. Being an executable le, the UPMF should be prepared for Linux and Windows separately.

Usage:

```
# mlx_fwsfx_gen --source-dir <FW images directory> --out-dir <output directory> [--sfx-name <sfx file name>] [--phy-support -phy-img <phy-img>][--extra-args <args>]
```

## where:

| -- sourc e-dir   | Directory containing NVIDIA rmware images to be included in the package. This option may be used more than once to specify more than one source directory.                                                     |
|------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| --out- dir       | Species the output directory.                                                                                                                                                                                  |
| -- certi cate    | SSL certicate.                                                                                                                                                                                                 |
| --phy- suppo rt  | Generate extractor with mlxphyburn support.                                                                                                                                                                    |
| --phy- img       | PHY rmware image.                                                                                                                                                                                              |
| --sfx- name      | The self-extracting executable lename. The default name is mlxfwmanager- YYYYMMDD-<build number>, where build number is the previous maximum build number existing in the output directory incremented by one. |
| -- extra- args   | Extra args passed to mlxfwmanager default arguments. In the case of multiple args, the args are separated by commas. For example: [--extra-args --ret-lvim,-- online]                                          |

UPMF Package Generation Flow

<!-- image -->

## UPMF Generation Example

The below example packs 3 rmware binaries (named fw-ConnectX-3-1.bin, fw-ConnectX3-2.bin, fw-ConnectX-3-3.bin) located in the directory '/tmp/fw-ConnectX-3-dir/' into a Linux UPMF package named /tmp/mlxfwmanager-20171004-1.

mlx\_fwsfx\_gen --source-dir /tmp/fw-ConnectX-3Pro-dir/ --out-dir /tmp/ Package name: /tmp/mlxfwmanager- 20171004 - 1 Contents: Source dirs: /tmp/fw-ConnectX-3Pro-dir Adding file: /etc/mft/ca-bundle.crt sfx\_stub file: /usr/bin/mlx\_sfx\_stub Creating intermediate MFA archive from binary files: 4779 -314A-X00\_Ax~ATT1090111023.bin Huawei\_TD70VMTA\_VA\_CX3Pro\_2P\_40G\_Ax~HUA0020010017.bin Inventec\_U50\_CX3Pro\_10GE\_A1~INV0010110023.bin MCX342A-XCQ\_Ax~MT\_1680116023.bin MCX353A-FCC\_Ax~MT\_1100111019.bin mfa tool: /usr/bin/mlx\_mfa\_gen

```
mfa cmd: /usr/bin/mlx_mfa_gen -p /tmp/OMs1D5PvHq/srcs.mfa -s /tmp/fw-ConnectX-3Pro-dir Adding bins from /tmp/fw-ConnectX-3Pro-dir Files copied: 5 Querying images ... Files queried: 5 Compressing ... ( this may take a minute) Archive: /tmp/OMs1D5PvHq/srcs.mfa Total time: 0m3s Adding file: /tmp/OMs1D5PvHq/srcs.mfa Adding file: /usr/bin/mlxfwmanager Creating zip /tmp/OMs1D5PvHq/zippackage.zip adding: srcs.mfa (deflated 0 %) adding: mlxfwmanager (deflated 52 %) adding: ca-bundle.crt (deflated 45 %) sfx auto-run command: mlxfwmanager -u --log-on-update --ssl-certificate %ca-bundle.crt% %current-dir% %argv% Log name: /tmp/mlxfwmanager20171004 -1 .log
```

UPMF Generation with PHY Binary Example

The below example packs 3 rmware binaries (named fw-ConnectX-3-1.bin, fw-ConnectX3-2.bin, fw-ConnectX-3-3.bin) located in the directory '/tmp/fw-ConnectX-3-dir/' and a PHY image '/tmp/Firmware\_1.37.10\_N32722.cld' into a Linux UPMF package named /tmp/mlxfwmanager-20141126-2.

```
mlx_fwsfx_gen --source-dir /tmp/fw-ConnectX3 -dir --out-dir /tmp --phy-support --phy-img /tmp/ Firmware_1. 37 .10_N32722.cld Creating /tmp/C04TldeQHr/phy_mfa direcotry Package name: /tmp/mlxfwmanager20141126 -2 Contents: Source dirs: /tmp/fw-ConnectX3 -dir
```

```
Adding file: /etc/mft/ca-bundle.crt sfx_stub file: /usr/bin/mlx_sfx_stub Creating intermediate MFA archive from binary files: fw-ConnectX3 -1 .bin fw-ConnectX3 -2 .bin fw-ConnectX3 -3 .bin mfa tool: /usr/bin/mlx_mfa_gen mfa cmd: /usr/bin/mlx_mfa_gen -p /tmp/YaH5BAoQ8q/srcs.mfa -s /tmp/fw-ConnectX3 -dir Adding bins from /tmp/fw-ConnectX3 -dir Files copied: 3 Querying images ... Files queried: 3 Compressing ... ( this may take a minute) Archive: /tmp/YaH5BAoQ8q/srcs.mfa Total time: 0m1s Adding file: /tmp/YaH5BAoQ8q/srcs.mfa Adding file: /usr/bin/mlxfwmanager Copying /tmp/Firmware_1. 37 .10_N32722.cld to /tmp/C04TldeQHr/phy_mfa Adding file: /tmp/Firmware_1. 37 .10_N32722.cld Adding file: /usr/bin/mlxphyburn Creating zip /tmp/YaH5BAoQ8q/zippackage.zip adding: srcs.mfa (deflated 0 %) adding: ca-bundle.crt (deflated 45 %) adding: phy_mfa/ (stored 0 %) adding: phy_mfa/Firmware_1. 37 .10_N32722.cld (deflated 44 %) adding: mlxfwmanager (deflated 57 %) adding: mlxphyburn (deflated 60 %) sfx auto-run command: mlxfwmanager -u --log-on-update --ssl-certificate %ca-bundle.crt% %current-dir% %argv% mlxphyburn auto-run command:
```

```
mlxphyburn %device% -i ./phy_mfa/Firmware_1. 37 Log name: /tmp/mlxfwmanager20141126 -2 .log
```

```
.10_N32722.cld b
```

## Updating Firmware Using an UPMF

Updating the rmware is done by simply executing the UPMF. Most of the command line options of the mlxfwmanager tool apply also for the UPMF.

For further detail, please refer to mlxfwreset - Loading Firmware on 5th Generation Devices Tool.

Some of the most commonly used command line options are:

| -- force   | Force rmware update even if the rmware in the UPMF is not newer than the one on the device.   |
|------------|-----------------------------------------------------------------------------------------------|
| --yes      | Non-interactive mode - assume 'yes' to all questions.                                         |

In addition to the mlxfwmanager tool command line options, the UPMF has 2 additional options:

Additional UPMF self extractor options:

| --sfx-extract-dir <dir>   | Use <dir> for temporary les during execution                                          |
|---------------------------|---------------------------------------------------------------------------------------|
| --sfx-no-pause            | Do not wait for user keypress after completion. Note: This ag is used in Windows OSs. |

Extraction Example

```
# mlxfwmanager20130717 -1 --sfx-extract-dir ./mydir --sfx-extractonly Extracting to mydir/mlxfwmanager20130717 -1 ... Done
```

Run the rmware update command:

# ./mydir/mlxfwmanager20130717 -1 /mlxfwmanager -u

## mlxarchive - Binary Files Compression Tool

<!-- image -->

## Note

mlxarchive is not installed by default, and requires installing MFT with the --oem option.

The mlxarchive tool allows the user to create a le with the MFA2 extension. The new le contains several binary les of a given rmware for dierent adapter cards.

mlxarchive accepts the following attributes as its input:

- --bins-dir - The path to a folder with the binary les that will be included in the MFA2 le
- --version - The MFA2 le's version
- --out-le - The output of the mlxarchive le (MFA2 le)
- -m|--mfa2-le mfa2\_le - MFA2 le to parse

Example:

```
mlxarchive --bins-dir /full/path/to/bin/directory/ --version 1.1 . 1 --out-file out.mfa2 mlxarchive --mfa2-file out.mfa2 Creation Time  : 2019 -09 -18 08 : 35 : 43 Devices 2 PSID : <…> Num of Images 1
```

```
Index 0 Version : 10.16 . 1200 Date   : 2019 -09 -18 08 : 35 : 43 PSID : <…> Num of Images 1 Index 1 Version : 10.16 . 1200 Date : 2019 -09 -18 08 : 35 : 43
```

## mlxarchive Synopsis

```
[--help] [--version version] [--out-file out_file] [--bins-dir bins_dir] [-m|--mfa2-file mfa2_file]
```

where:

| --help                    | Shows the help message and exit               |
|---------------------------|-----------------------------------------------|
| --version version         | MFA2's version in the following format: x.x.x |
| --out-le out_le           | The output le                                 |
| -bins-dir bins_dir        | The directory with the binaries les           |
| -m&#124;--mfa2-le mfa2_le | Mfa2 le to parse                              |

<!-- image -->

## Info

The .mfa2 le can be used with ethtool to burn adapter cards rmware. The procedure is described in Updating Firmware Using ethtool/devlink and .mfa2 File section.

## mlxcong - Changing Device Conguration Tool

The mlxcong tool allows the user to change some of the device congurations without reburning the rmware. The conguration is kept after reset.

By default, mlxcong shows the congurations that will be loaded in the next boot. For 5th generation devices, it is also possible to query the default congurations and the congurations that are used by the current running rmware.

## Tool Requirements

- mst driver loaded
- OFED/WinOF driver to be installed and enabled
- Access to the device through the PCI interface (pciconf/pci\_cr)
- Changing device congurations enabled.

<!-- image -->

## Note

For changes after a successful conguration to take eect, reboot the system.

## mlxcong Synopsis

```
# mlxconfig [Options] <commands> [Parameters]
```

where:

| -d&#124;--dev <device>   | Performs operation for a specied mst device.   |
|--------------------------|------------------------------------------------|

| -b&#124;--db <lename >                      | Use a specic database le.                                                                                                                                                                                                                                                                           |
|---------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| -f&#124;--le <conf.le>                      | Raw conguration le.                                                                                                                                                                                                                                                                                 |
| -h&#124;--help                              | Displays help message.                                                                                                                                                                                                                                                                              |
| -v&#124;-- version                          | Displays version info.                                                                                                                                                                                                                                                                              |
| -e&#124;- enable_ve rbosity                 | Show default and current congurations. Note: For 5th generation (Group II) devices, the --enable_verbosity option works with ConnectX-4 rmware v12.14.0016 and above for querying the default congurations, and with ConnectX-4 rmware v12.17.1010 and above for querying the current congurations. |
| -y&#124;--yes                               | Answers yes in prompt.                                                                                                                                                                                                                                                                              |
| -a&#124;-- all_attrs                        | Show all attributes in the XML template.                                                                                                                                                                                                                                                            |
| -p&#124;-- private_ke y                     | pem le for private key.                                                                                                                                                                                                                                                                             |
| -u&#124;-- key_uuid                         | keypair uuid.                                                                                                                                                                                                                                                                                       |
| -eng&#124;-- openssl_e ngine                | OpenSSL engine name.                                                                                                                                                                                                                                                                                |
| -k&#124;-- open_ssl_ key_id                 | OpenSSL key identier                                                                                                                                                                                                                                                                                |
| -- aws_hsm                                  | Sign in 3S environment.                                                                                                                                                                                                                                                                             |
| -l&#124;-- private_ke y_label               | Private key label to use for 3S HSM sign.                                                                                                                                                                                                                                                           |
| -t&#124;-- device_ty pe <switch/h ca/linkx> | Specify the device type.                                                                                                                                                                                                                                                                            |

| -s&#124;-- session_id     | Specify the session id for token keep alive session.                                                                                                            |
|---------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| -st&#124;-- session_ti me | Specify session time for token keep alive session.                                                                                                              |
| -tkn&#124;-- token_typ e  | Specify token type.                                                                                                                                             |
| -- sign_algor ithm        | Specify a signature algorithm from the following: RSA4k, RSA3k or ECDSA256.                                                                                     |
| -- nested_to ken          | Include challenge response for ArcusE.                                                                                                                          |
| clear_sem aphore          | Clear the tool's semaphore                                                                                                                                      |
| i[show_co nfs]            | Display information about all congurations                                                                                                                      |
| q[uery]                   | Queries the supported congurations. Note: Query command will query a single device if a device is specied. Otherwise, it will query all devices on the machine. |
| r[eset]                   | Resets congurations to their default value                                                                                                                      |
| s[et]                     | Sets congurations to a specic device                                                                                                                            |
| set_raw                   | Sets raw conguration le (5th generation/Group II devices only)                                                                                                  |
| get_raw                   | Gets raw conguration le (5th generation/Group II devices only)                                                                                                  |
| backup                    | Backs up congurations to a le (only 5th generation (Group II) devices). Use set_raw command to restore le.                                                      |
| gen_tlvs_f ile            | Generate a List of all TLVs. TLVs output le name must be specied                                                                                                |
| g[en_xml_ template]       | Generate an XML template. TLVs input le name and XML output le name must be specied                                                                             |
| xml2raw                   | Generate a Raw le from an XML le. XML input le name and raw output le name must be specied                                                                      |
| raw2xml                   | Generate an XML le from a Raw le. raw input le name and XML output le name must be specied                                                                      |

| xml2bin                   | Generate binary conguration dump le from XML le. XML input le name and bin output le name must be specied.   |
|---------------------------|--------------------------------------------------------------------------------------------------------------|
| create_co nf              | Generate conguration le from XML le. XML input le name and bin output le name must be specied.               |
| apply                     | Apply a conguration le, that was created with create_conf command. bin input le name must be specied.        |
| challenge_ request        | Send a token challenge request to the device. Token type must be specied.                                    |
| remote_to ken_keep_ alive | Start a remote token session for a specied time. session id must be specied.                                 |
| token_sup ported          | Query which tokens are supported.                                                                            |
| query_tok en_sessio n     | Query the status of a token session.                                                                         |
| end_token _session        | End an active token session.                                                                                 |

## Bifurcation Conguration

Before working with the Lego Softbank CG1 and Lego C2 avors, make sure that the device is set to NIC mode (CPU as a RC). Please use the following commands, as specied in the "CPU as RC" column.

## Lego Conguration

| Conguratio n of Lego Systems     | CPU as RC                                                                                                                     | DPU as RC                                                                                                                            |
|----------------------------------|-------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------|
| Conguratio n to bifurcation mode | To congure a BlueField-3 card as a "CPU is RC" of NVMe (DPU as PCIe switch): mlxconfig -d /dev/mst/mt41692_pciconf0 - y reset | To congure a BlueField-3 card as a "DPU is RC" of NVMe (using SNAP towards the CPU): mlxconfig -d /dev/mst/mt41692_pciconf0 -y reset |

| Conguratio n of Lego Systems   | CPU as RC                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | DPU as RC                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|--------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|                                | mlxconfig -d /dev/mst/mt41692_pciconf0 - y s PCI_SWITCH0_UPSTRAEM_PORT_B US=0 mlxconfig -d /dev/mst/mt41692_pciconf0 - y s PCI_SWITCH0_UPSTRAEM_PORT_P EX=0 mlxconfig -d /dev/mst/mt41692_pciconf0 - y s PCI_BUS00_HIERARCHY_TYPE=1 mlxconfig -d /dev/mst/mt41692_pciconf0 - y s PCI_BUS00_WIDTH=5 mlxconfig -d /dev/mst/mt41692_pciconf0 - y s PCI_BUS00_SPEED=4 mlxconfig -d /dev/mst/mt41692_pciconf0 - y s PCI_BUS10_HIERARCHY_TYPE=1 mlxconfig -d /dev/mst/mt41692_pciconf0 - y s PCI_BUS10_WIDTH=3 mlxconfig -d /dev/mst/mt41692_pciconf0 - y s PCI_BUS10_SPEED=4 mlxconfig -d /dev/mst/mt41692_pciconf0 - y s PCI_BUS12_HIERARCHY_TYPE=1 mlxconfig -d /dev/mst/mt41692_pciconf0 - y s PCI_BUS12_WIDTH=3 | mlxconfig -d /dev/mst/mt41692_pciconf0 -y s PCI_BUS00_HIERARCHY_TYPE=0 mlxconfig -d /dev/mst/mt41692_pciconf0 -y s PCI_BUS00_WIDTH=5 mlxconfig -d /dev/mst/mt41692_pciconf0 -y s PCI_BUS00_SPEED=4 mlxconfig -d /dev/mst/mt41692_pciconf0 -y s PCI_BUS10_HIERARCHY_TYPE=2 mlxconfig -d /dev/mst/mt41692_pciconf0 -y s PCI_BUS10_WIDTH=3 mlxconfig -d /dev/mst/mt41692_pciconf0 -y s PCI_BUS10_SPEED=4 mlxconfig -d /dev/mst/mt41692_pciconf0 -y s PCI_BUS12_HIERARCHY_TYPE=2 mlxconfig -d /dev/mst/mt41692_pciconf0 -y s PCI_BUS12_WIDTH=3 mlxconfig -d /dev/mst/mt41692_pciconf0 -y s PCI_BUS12_SPEED=4 mlxconfig -d /dev/mst/mt41692_pciconf0 -y s PCI_BUS14_HIERARCHY_TYPE=2 mlxconfig -d /dev/mst/mt41692_pciconf0 -y s PCI_BUS14_WIDTH=3 |

| Conguratio n of Lego Systems   | CPU as RC                                                                                                                                                                                                                                                                                                                                                                                                                                            | DPU as RC                                                                                                                                                                                                                                                        |
|--------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|                                | mlxconfig -d /dev/mst/mt41692_pciconf0 - y s PCI_BUS12_SPEED=4 mlxconfig -d /dev/mst/mt41692_pciconf0 - y s PCI_BUS14_HIERARCHY_TYPE=1 mlxconfig -d /dev/mst/mt41692_pciconf0 - y s PCI_BUS14_WIDTH=3 mlxconfig -d /dev/mst/mt41692_pciconf0 - y s PCI_BUS14_SPEED=4 mlxconfig -d /dev/mst/mt41692_pciconf0 - y s PCI_BUS16_HIERARCHY_TYPE=1 mlxconfig -d /dev/mst/mt41692_pciconf0 - y s PCI_BUS16_WIDTH=3 mlxconfig -d /dev/mst/mt41692_pciconf0 - | mlxconfig -d /dev/mst/mt41692_pciconf0 -y s PCI_BUS14_SPEED=4 mlxconfig -d /dev/mst/mt41692_pciconf0 -y s PCI_BUS16_HIERARCHY_TYPE=2 mlxconfig -d /dev/mst/mt41692_pciconf0 -y s PCI_BUS16_WIDTH=3 mlxconfig -d /dev/mst/mt41692_pciconf0 -y s PCI_BUS16_SPEED=4 |
| Conguring the card in NIC mode | # mlxconfig -d /dev/mst/mt41692_pciconf0 s INTERNAL_CPU_OFFLOAD_ENGINE =1                                                                                                                                                                                                                                                                                                                                                                            | # mlxconfig -d /dev/mst/mt41692_pciconf0 s INTERNAL_CPU_OFFLOAD_ENGIN E=1                                                                                                                                                                                        |

## Examples of mlxcong Usage

## Querying the Device Conguration

To query the device's conguration, use the following command line:

# mlxconfig -d &lt;device&gt; query

ConnectX-3 Example:

# mlxconfig -d /dev/mst/mt4099\_pciconf0 q

Device type: ConnectX-

3

PCI device: /dev/mst/

/dev/mst/mt4099\_pciconf0

Device 1 :

-----------

Configurations:           Next Boot

SRIOV\_EN               True(

1 )

NUM\_OF\_VFS

16

WOL\_MAGIC\_EN\_P1        False(

0 )

WOL\_MAGIC\_EN\_P2        False(

0 )

## Note

N/A means that the device default conguration is set.

## Note

For Array type parameters, the query command will not show a value for it. It will only show you the word "Array" and the range of the array.

- For example: HOST\_CHAINING\_DESCRIPTORS Array[0..7]

- To query the fth element in the array, run: mlxcong -d &lt;device&gt; query HOST\_CHAINING\_DESCRIPTORS[5]
- To specify a range: mlxcong -d &lt;device&gt; query HOST\_CHAINING\_DESCRIPTORS[3..7]
- To set the fth element in the array, run: mlxcong -d &lt;device&gt; set HOST\_CHAINING\_DESCRIPTORS[5]=3
- Or you can set value for more than one element: mlxcong -d &lt;device&gt; set HOST\_CHAINING\_DESCRIPTORS[3..7]=3

## ConnectX-4 Lx Example:

```
# mlxconfig -d /dev/mst/mt4117_pciconf0 --enable_verbosity q Device # 1 : ----------Device type: ConnectX4LX PCI device: /dev/mst/mt4117_pciconf0 Configurations:      Default     Current       Next Boot * NUM_OF_VFS 8 5 5 SRIOV_EN           True( 1 )     True( 1 )      True( 1 ) The '*' shows parameters with next value different from default /current value.
```

## Setting Device Conguration

To set the device conguration, use the following command line:

```
# mlxconfig -d <device> set [Parameters....]
```

## Example:

```
# mlxconfig -d /dev/mst/mt4099_pciconf0 set WOL_MAGIC_EN_P2= 1 NUM_OF_VFS= 24 Device type: ConnectX3 PCI device: /dev/mst/mt4099_pciconf0 Configurations:      Next Boot       New NUM_OF_VFS 16 24 WOL_MAGIC_EN_P2     False( 0 )        True( 1 ) Apply new Configuration?(y/n) [n]: y Applying... Done! -I- Please reboot the system to load new configurations.
```

## Resetting Device Conguration to Default

To reset the device conguration to default, use the following command line:

```
# mlxconfig -d <device> reset
```

## Example:

```
# mlxconfig -d /dev/mst/mt4099_pciconf0 reset Reset configuration for device /dev/mst/mt4099_pciconf0? ? (y/n) [n] : y Applying... Done! -I- Please power-cycle device to load new configurations. >mlxconfig -d /dev/mst/mt4099_pciconf0 query
```

```
Device 1 : ----------Device type: ConnectX3 PCI Device: /dev/mst/mt4099_pciconf0 Configurations:         Next Boot SRIOV_EN              True( 1 ) NUM_OF_VFS 8 WOL_MAGIC_EN_P1       False( 0 ) WOL_MAGIC_EN_P2       False( 0 )
```

## Using mlxcong

## Using mlxconifg with PCI Device in Bus Device Function (BDF) Format

In order to access device in BDF format via conguration cycles, use "pciconf-" as prex to the device.

Example:

```
# mlxconfig -d 0000 : 86 : 00.0 q Device # 1 : ----------Device type:    ConnectX5 Name:           MCX556A-ECA_Ax Description:    ConnectX5 VPI adapter card; EDR IB (100Gb/s) and 100GbE; dual-port QSFP28; PCIe3. 0 x16; tall bracket; ROHS R6 Device: 0000 : 86 : 00.0 Configurations:                              Next Boot MEMIC_BAR_SIZE 0 MEMIC_SIZE_LIMIT                    _256KB( 1 )
```

```
HOST_CHAINING_MODE                  DISABLED( 0 ) HOST_CHAINING_CACHE_DISABLE         False( 0 ) HOST_CHAINING_DESCRIPTORS           Array[ 0 .. 7 ] HOST_CHAINING_TOTAL_BUFFER_SIZE     Array[ 0 .. 7 ] FLEX_PARSER_PROFILE_ENABLE 0 FLEX_IPV4_OVER_VXLAN_PORT 0 ROCE_NEXT_PROTOCOL 254 ESWITCH_HAIRPIN_DESCRIPTORS         Array[ 0 .. 7 ] ESWITCH_HAIRPIN_TOT_BUFFER_SIZE     Array[ 0 .. 7 ] PF_BAR2_SIZE 0 NON_PREFETCHABLE_PF_BAR             False( 0 ) VF_VPD_ENABLE                       False( 0 ) STRICT_VF_MSIX_NUM                  False( 0 ) VF_NODNIC_ENABLE                    False( 0 ) NUM_OF_VFS 0 PARTIAL_WRITE_CACHE_MODE            DEVICE_DEFAULT( 0 ) PF_BAR2_ENABLE                      False( 0 ) SRIOV_EN                            False( 0 ) PF_LOG_BAR_SIZE 5 .............
```

## Using mlxcong to Set IB/ETH Parameters

In order to set IB/ETH parameters through mlxcong, use the following command line:

```
# mlxconfig -d <device> set [LINK_TYPE_P1=<link_type>] [LINK_TYPE_P2=<link_type>]
```

Example: Conguring both ports as InniBand:

```
# mlxconfig -d /dev/mst/mt4119_pciconf0 set LINK_TYPE_P1= 1 LINK_TYPE_P2= 1
```

```
Device # 1 : ----------Device type:    ConnectX5 Name:           MCX556A-ECA_Ax Description:    ConnectX5 VPI adapter card; EDR IB (100Gb/s) and 100GbE; dual-port QSFP28; PCIe3. 0 x16; tall bracket; ROHS R6 Device:         /dev/mst/mt4119_pciconf0 Configurations:                              Next Boot       New LINK_TYPE_P1                        ETH( 2 ) IB( 1 ) LINK_TYPE_P2                        ETH( 2 ) IB( 1 ) Apply new Configuration? (y/n) [n] : y Applying... Done! -I- Please reboot machine to load new configurations.
```

## Using mlxcong to Set SR-IOV Parameters

In order to set SR-IOV parameters through mlxcong, use the following command line:

```
# mlxconfig -d <device> set [SRIOV_EN=< 0 | 1 >] [NUM_OF_VFS=<NUM>]
```

Example: Turning on SR-IOV and enabling 8 Virtual Functions per Physical Function:

```
# mlxconfig -d /dev/mst/mt4115_pciconf0 set SRIOV_EN= 1 NUM_OF_VFS= 8 Device # 1 : ----------Device type:    ConnectX4 PCI device:     /dev/mst/mt4115_pciconf0
```

```
Configurations:     Next Boot      New SRIOV_EN 0 1 NUM_OF_VFS 0 8 Apply new Configuration? ? (y/n) [n] : y Applying... Done! -I- Please reboot machine to load new configurations.
```

## Using mlxcong to Set Preboot Settings

For a full description of the preboot congurable parameters refer to Supported Congurations and their Parameters under "Preboot Settings".

Example: Enable boot option ROM on port 1, set boot retries to 3 and set the boot protocol to PXE (on ConnectX-3 Pro cards only).

```
# mlxconfig -d /dev/mst/mt4103_pciconf0 set BOOT_OPTION_ROM_EN_P1= 1 BOOT_RETRY_CNT_P1= 3 LEGACY_BOOT_PROTOCOL_P1= 1 Device # 1 : ----------Device type:   ConnectX3Pro PCI device:    /dev/mst/mt4103_pciconf0 Configurations:             Next Boot     New BOOT_OPTION_ROM_EN_P1     False( 0 )      True( 1 ) BOOT_RETRY_CNT_P1 0 3 LEGACY_BOOT_PROTOCOL_P1 2 1 Apply new Configuration? ? (y/n) [n] : y Applying... Done! -I- Please reboot machine to load new configurations.
```

Example: Congure VLAN ID to 3 on port 2

```
# mlxconfig -d /dev/mst/mt4119_pciconf0 set BOOT_VLAN= 3 Device # 1 : ----------Device type:    ConnectX5 Name:           MCX556A-ECA_Ax Description:    ConnectX5 VPI adapter card; EDR IB (100Gb/s) and 100GbE; dual-port QSFP28; PCIe3. 0 x16; tall bracket; ROHS R6 Device:         /dev/mst/mt4119_pciconf0 Configurations:                              Next Boot       New BOOT_VLAN 1 3 Apply new Configuration? (y/n) [n] : y Applying... Done! -I- Please reboot machine to load new configurations.
```

## Using mlxcong to Split a Port in a Remotely Managed Switch

The break-out cable is a unique NVIDIA capability, where a single physical quad-lane HDR or NDR port is divided into 2 dual-lane ports. It maximizes the exibility of the end user to use the NVIDIA switch with a combination of dual-lane and quad-lane interfaces according to the specic requirements of its network. All system ports may be split into 2-lane ports. Splitting a port changes the notation of that port -

- In HDR ports:

From x/y to x/y/z, with 'x/y' indicating the previous notation of the port prior to the split, and 'z' indicating the number of the resulting sub-physical port (1,2). Each subphysical port is then handled as an individual port. For example, splitting port 5 into 2 lanes gives the following new ports: 1/5/1 &amp; 1/5/2.

- In NDR ports:

From x/y/z to x/y/z/i, with 'x/y/z' indicating the previous notation of the port prior to the split, and 'i' indicating the number of the resulting single-lane port (1,2). Each sub-physical port is then handled as an individual port. For example, splitting port 1/5/1 into 2 lanes results in ports 1/5/1/1 and 1/5/1/2.

<!-- image -->

To enable the port split, the following actions are required:

Step 1. Set the Split Mode in a Remotely Managed Switch.

# mlxconfig -d &lt;device&gt;set SPLIT\_MODE=

## Example:

# mlxconfig -d /dev/mst/mt54000\_pciconf0 set SPLIT\_MODE= 1 Device # 1 : ---------- Device type:     Quantum Name:            N/A Description:     N/A Device:          /dev/mst/mt54000\_pciconf0 Configurations:    Next Boot                 New SPLIT\_MODE       NO\_SPLIT\_SUPPORT( 0 )       SPLIT\_2X( 1 )

```
1
```

To create a query for the Split Mode parameter using mlxcong:

```
# mlxconfig -d <device> q SPLIT_MODE
```

## Example:

# mlxconfig -d /dev/mst/mt54000\_pciconf0 q SPLIT\_MODE Device # 1 : ----------Device type:    Quantum Name:           N/A Description:    N/A Device:         /dev/mst/mt54000\_pciconf0 Configurations:   Next Boot SPLIT\_MODE        SPLIT\_2X( 1 )

Step 2. Split a Port in a Remotely Managed Switch.

- To split a specic port for one or more ports of (1-64) using mlxcong:

```
1
```

```
# mlxconfig -d <device> set SPLIT_PORT[<port_num>/<port_range>]=
```

## Note

Please note that although the command, is 'set SPLIT\_PORT[33..64]', it splits a specic port for one or more ports of the higher ports (33-40).

Please note that the rst port is set as 1, e.g., [1], [1..64].

- How to turn on the split port for the rst port only:
- How to turn on the split port for the rst 32 ports (range of ports):
- How to turn on the split port for the last 8 ports :

```
mlxconfig -d /dev/mst/SW_MT54000_EVB-SX-1_L00_lid-0x0001 set SPLIT_PORT[ 1 ]= 1
```

```
mlxconfig -d /dev/mst/SW_MT54000_EVB-SX-1_L00_lid-0x0001 set SPLIT_PORT[ 1 .. 32 ]= 1
```

mlxconfig -d /dev/mst/SW\_MT54000\_EVB-SX-1\_L00\_lid-0x0001 SPLIT\_PORT[ 57 .. 64 ]= 1

- How to turn o the split port for port 40 :

mlxconfig -d /dev/mst/SW\_MT54000\_EVB-SX-1\_L00\_lid-0x0001 SPLIT\_PORT[ 40 ]= 0

- How to query the split port for the rst 32 ports :

mlxconfig -d /dev/mst/SW\_MT54000\_EVB-SX-1\_L00\_lid-0x0001 SPLIT\_PORT[ 1 .. 32 ]

```
set
```

```
set
```

```
query
```

Step 3. Reboot the switch, or run:

```
flint -d <device> swreset
```

To disable the port split, the following actions are required:

Step 1. Disable the Split Ports in a Remotely Managed Switch:

- To unsplit a specic port for one or more ports (1-32) using mlxcong:

```
# mlxconfig -d <device> set SPLIT_PORT[<port_num>/<port_range>]= 0
```

Step 2. Disable the Split Mode in a Remotely Managed Switch.

```
# mlxconfig -d <device> set SPLIT_MODE= 0
```

## mlxcong Raw Conguration Files

mlxcong allows applying raw conguration le for a pre-set conguration. Raw conguration les are intended for advanced users. This document does not cover the generation of such les.

Set the raw conguration le:

```
# mlxconfig -f ./tlv_file.conf -d /dev/mst/mt4115_pciconf1 set_raw Raw TLV # 1 Info: Length: 0xc Version: 0 OverrideEn: 1
```

```
Type: 0x00000080 Data: 0xa0000000 0xa0020010 0x00000000 Raw TLV # 2 Info: Length: 0x4 Version: 0 OverrideEn: 1 Type: 0x01020012 Data: 0x0000000b Raw TLV # 3 Info: Length: 0x8 Version: 0 OverrideEn: 1 Type: 0x00000190 Data: 0x00000010 0x00007d00 Raw TLV # 4 Info: Length: 0x4 Version: 0 OverrideEn: 1 Type: 0x00000082 Data: 0x0000000c Operation intended for advanced users. Are you sure you want to apply raw TLV file? ? (y/n) [n] : y Applying... Done! -I- Please reboot machine to load new configurations.
```

<!-- image -->

## Note

Never apply les from an unreliable source.

## mlxcong Commands

## mlxcong Backup Command

The backup command is used to save the current non-volatile congurations (TLV) in the device into a le in raw TLV syntax so it can be restored anytime using the set\_raw command.

mlxcong backup command allows backing up the all of the congurations which are related only to the PCI Physical Function associated with the given MST device. To back up all of the device congurations, perform the operation from every PCI Physical Function the device exposes. Restoring the congurations must be made from the matching PCI Physical Function.

<!-- image -->

## Note

In a MultiHost environment, these operations are required to be executed per host.

```
# mlxconfig -d /dev/mst/mt4117_pciconf0 -f /tmp/backup.conf backup Collecting... Saving output... Done! # cat /tmp/backup.conf MLNX_RAW_TLV_FILE % TLV Type: 0x00000400 , Writer ID: ICMD MLXCONFIG( 0x09 ), Writer Host ID: 0x00 0x00000014 0x00000400 0x00000000 0x00000000 0x000e0000 0x001000f6 0x20160526 0x1 # mlxconfig -d /dev/mst/mt4117_pciconf0 -f /tmp/backup.conf set_raw Raw TLV # 1 Info: Length: 0x14
```

```
Version: 0 OverrideEn: 0 Type: 0x00000400 Data: 0x00000000 0x000e0000 0x001000f6 0x20160526 0x11250000 Operation intended for advanced users. Are you sure you want to apply raw TLV file? ? (y/n) [n] : y Applying... Done! -I- Please reboot machine to load new configurations.
```

## Generating an XML Template for the Congurations

Users can generate an XML le that contains a template for the congurations. The template describes the congurations and their parameters. No values are included in the template.

To generate such a template, run the gen\_tlvs\_le command. This command will generate a le containing a list of all supported congurations by mlxcong, with a zero appearing in the end of each conguration. To choose a conguration, change the 0 to 1, then save the le and run the gen\_xml\_template command. An XML le containing the required congurations will be generated.

Example:

```
# mlxconfig gen_tlvs_file /tmp/confs.txt Saving output... Done! # cat /tmp/confs.txt nv_host_to_bmc 0 nv_kdnet_data 0 nv_fpga_data 0 nv_packet_pacing 0 nv_debug_mode 0 nv_global_pci_conf 0
```

In order to include the nv\_kdnet\_data conguration in the template, change the 0 to 1, as demonstrated in the following example.

## Example:

```
nv_kdnet_data 1 #mlxconfig gen_xml_template /tmp/confs.txt /tmp/template.xml Saving output... Done! #cat /tmp/template.xml <?xml version= "1.0" encoding= "UTF-8" ?> <config xmlns= "http://www.mellanox.com/config" > <nv_kdnet_data> <!-- Legal Values: False/True --> <kdnet_en></kdnet_en> </nv_kdnet_data> </config>
```

## Advance Options

Add the -a ag In order to allow advance options in the XML generated le. When using this ag, each TLV in the XML le has additional attributes that must be lled.

by default, all TLVs will be at MLNX priority. Other possible values are OEM and USER.

## mlxcong xml2raw Command

The xml2raw command is an easy way to generate a awless raw conguration le that can be used in the set\_raw command. The input for the command is an XML le that contains the data of the required congurations. To generate an XML le and ll it with the desired values, run the commands from Generating an XML Template for the Congurations, and then use the xml2raw command to generate a raw le.

Example:

```
# cat /tmp/template.xml <?xml version= "1.0" encoding= "UTF-8" ?> <config xmlns= "http://www.mellanox.com/config" > <nv_kdnet_data> <!-- Legal Values: False/True --> <kdnet_en>True</kdnet_en> </nv_kdnet_data> </config> #mlxconfig xml2raw /tmp/template.xml /tmp/confs.raw Saving output... Done! #cat /tmp/confs.raw MLNX_RAW_TLV_FILE 0x03000004 0x00000085 0x00000000 0x80000000
```

## mlxcong xml2bin Command

The xml2bin command is an easy way to generate a binary le that contains a binary dump of congurations. The input for the command is an XML le that contains the data of the required congurations. To generate an XML le and ll it with the desired values, run the commands from Section 2.4.10, and then use the xml2bin command to generate a binary le.

Example:

```
#mlxconfig xml2bin /tmp/template.xml /tmp/confs.bin Saving output... Done! # hexdump -C /tmp/confs.bin 00000000 80 00 00 00 |....|
```

## mlxcong create\_conf Command

The create\_conf command assists in creating an NV conguration le that can be used for LifeCycle and Secure Firmware Updates purposes. The ow for creating a conguration le is the same as the ow for xml2bin. The user must provide the command with an XML le containing the required congurations and their values. The command can sign the conguration le, if the user provides a private key and UUID. The sign result will be appended to the end of the conguration le. If no private key and UUID are provided, the tool will compute an SHA256/SHA512 digest and append it to the le. The generated signature will be used by the rmware for authentication purposes.

<!-- image -->

<!-- image -->

## Note

Currently the only supported NV congurations types are CS tokens, Debug tokens, BTC tokens, and MLNX ID which are used for Secure Firmware Updates. Additionally, it supports two RSA keys of 2048 or 4096 bits length for all tokens except BTC which supports only 4096 bits.

## Note

The NV congurations les must have the applicable\_to conguration.

## Examples:

# mlxconfig create\_conf --private\_key privatekey.pem --key\_uuid "29ee36ee-13b7-11e7-83de-0cc47a6d39d2" /tmp/template.xml /tmp/nvconf.bin Saving output...

```
Done! # mlxconfig create_conf --private_key privatekey.pem --key_uuid "29ee36ee-13b7-11e7-83de-0cc47a6d39d2" /tmp/template.xml /tmp/nvconf.bin --openssl_engine pkcs11 --openssl_key_id "pkcs11:serial=0123456789abcdef;token=My%20token%201;type=private;object=example_pkey;id=%12%34% --key_uuid "e0129552-13ba-11e7-a990-0cc47a6d39d2" /tmp/template.xml /tmp/nvconf.bin Saving output... Done!
```

## mlxcong apply Command

The apply command can be used to apply the NV congurations les to the rmware using the apply command. Only Firmware that supports applying congurations les can be used.

Example:

```
# mlxconfig -d /dev/mst/mt4115_pciconf0 apply /tmp/nvconf.bin Applying... Done!
```

## MFT Supported Congurations and Parameters

<!-- image -->

- Note

The list of MFT Supported Congurations and Parameters is available by running the 'mlxconfig -d &lt;device&gt; show\_confs' command.

## Note

Before setting the number of VFs in SR-IOV, make sure your system can support that number of VFs. If your hardware and software cannot support that number, this may cause your system to cease working. Therefore, mlxcong protects the user by making sure that when setting SR-IOV

parameters, for ConnectX-3 and ConnectX-3 Pro, the value of NUM\_OF\_VFS*PCI\_BAR\_SIZE (1)  must not exceed 512. For 5th generation devices (Group II devices), however, the value is dependent on the rmware. Also, NUM\_OF\_VFS must not exceed the limit dened by the rmware (127 VFs upper bound). The same calculation applies to BAR size settings.

(1) . PCI\_BAR\_SIZE refers to the PCI BAR size per function, either physical or virtual.

## Note

In case there were no server booting after enabling SR-IOV, please refer to Troubleshooting.

## Note

Support was added to set some of the parameters in mlxcong in textual values in addition to the numerical values that are still supported. For example: LINK\_TYPE\_P1 can be set as follows: LINK\_TYPE\_P1=ETH, instead of: LINK\_TYPE\_P1=2

Note that the textual values are case insensitive (either 'True' or 'true' are accepted).

## int - Firmware Burning Tool

The int (Flash interface) utility performs the following functions:

- Burns a binary rmware image to the Flash device attached to an adapter or a switch device.
- Burns an Expansion ROM image to the Flash device attached to adapters.
- Queries for rmware attributes (version, GUIDs, UIDs, MACs, PSID, etc.)
- Enables executing various operations on the Flash memory from the command line (for debug/production).
- Disables/enables the access to the device's hardware registers, and changes the key used for enabling. This feature is functional only if the burnt rmware supports it.

## int Synopsis

```
flint [OPTIONS] <command> [parameters...]
```

## Tool Options

| --allow_rom_change   | Allows burning/removing a ROM to/from Firmware image when product version is present.                                                                        |
|----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| -banks <banks>       | Set the number of attached ash devices (banks)                                                                                                               |
| -blank_guids         | Burn the image with blank GUIDs and MACs (where applicable). These values can be set later using the "sg" command (see details below). Commands aected: burn |
| -clear_semaphore     | Force clear the ash semaphore on the device. No command is allowed when this ag is used.                                                                     |

|                                           | NOTE: May result in system instability or ash corruption if the device or another application is currently using the ash. Exercise caution.                                                                                                                                                                    |
|-------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| --cpu_util <CPU_UTIL>                     | Use this ag to reduce CPU utilization while burning, Windows only. Legal values are from 1 (lowest CPU) to 5 (highest CPU)                                                                                                                                                                                     |
| -d[evice] <device>                        | Device ash is connected to. Commands aected: all                                                                                                                                                                                                                                                               |
| -dual_image                               | Make the burn process burn two images on ash (previously default algorithm). Current default failsafe burn process burns a single image (in alternating locations). Commands aected: burn                                                                                                                      |
| -ash_params <type,log2size,num_of_ ashes> | Use the given parameters to access the ash instead of reading them from the ash. Supported parameters: Type: The type of the ash, such as: M25PXxx, M25Pxx, SST25VFxx, W25QxxBV, W25Xxx, AT25DFxxx, S25FLXXXP log2size: The log2 of the ash size num_of_ashes: the number of the ashes connected to the device |
| --ashed_version                           | When specied, only ashed fw version is fetched Commands aected: query                                                                                                                                                                                                                                          |
| -guid <GUID>                              | GUID base value. 4 GUIDs are automatically assigned to the following values: guid -> node GUID guid+1 -> port1 guid+2 -> port2 guid+3 -> system image GUID NOTE: port2 guid will be assigned even for a single port HCA - The HCA ignores this value. Commands aected: burn, sg                                |
| -guids <GUIDs...>                         | 4 GUIDs must be specied here. The specied GUIDs are assigned to the following elds, repectively: node, port1, port2 and system image GUID. NOTE: port2 guid must be specied even for a single port HCA. The HCA ignores this value. It can be set to 0x0. Commands aected: burn, sg                            |
| -h[elp]                                   | Prints this message and exits                                                                                                                                                                                                                                                                                  |

| -hh                            | Prints extended command help                                                                                                                                                               |
|--------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| --hmac_key <hmac_key>          | Path to the le containing the HMAC key (For FS4 image only).                                                                                                                               |
| --hsm                          | Flag to use with sign command. Will use HSM HW for encryption operations.                                                                                                                  |
| -i[mage] <image>               | Binary image le. Commands aected: burn, verify                                                                                                                                             |
| --ignore_dev_data              | Do not attempt to take device data sections from device (sections will be taken from the image. FS3 image only). Commands aected: burn                                                     |
| --key_uuid <uuid_le>           | UUID matching the given private key to be used by the sign command                                                                                                                         |
| --key_uuid2 <uuid_le>          | UUID matching the given private key to be used by the sign command                                                                                                                         |
| -log <log_le>                  | Prints the burning status to the specied log le                                                                                                                                            |
| --low_cpu                      | When specied, cpu usage will be reduced. Run time might be increased Commands aected: query                                                                                                |
| -mac <MAC>1                    | MAC address base value. 2 MACs are automatically assigned to the following values: mac -> port1 mac+1 -> port2 Commands aected: burn, sg                                                   |
| -macs <MACs...>1               | 2 MACs must be specied here. The specied MACs are assigned to port1, port2, respectively. Commands aected: burn, sg NOTE: -mac/-macs ags are applicable only for NVIDIA Ethernet products. |
| -no                            | Non-interactive mode - assume answer "no" to all questions. Commands aected: all                                                                                                           |
| -no_ash_verify                 | Do not verify each write on the ash.                                                                                                                                                       |
| --no_fw_ctrl                   | Do not attempt to work with the rmware Ctrl update commands.                                                                                                                               |
| -nofs                          | Burns image in a non failsafe manner.                                                                                                                                                      |
| --openssl_engine <engine name> | Name of the OpenSSL engine to be used by the sign/rsa_sign commands to work with the HSM hardware via OpenSSL API                                                                          |

<!-- image -->

|                                 | Warning Please be aware that OpenSSL engine will be deprecated in the next release.                                                                                                                                          |
|---------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| --openssl_key_id <key>          | Key identication string to be used by the sign/rsa_sign commands to work with the HSM hardware via OpenSSL API                                                                                                               |
| --output_le <string>            | Output le name for exporting the public key from PEM/BIN.                                                                                                                                                                    |
| - override_cache_replace ment 2 | Allow accessing the ash even if the cache replacement mode is enabled. NOTE: This ag is often referred to as -ocr NOTE: This ag is intended for advanced users only. Running in this mode may cause the rmware to hang.      |
| --private_key <key_le>          | Path to PEM formatted private key to be used by the sign command                                                                                                                                                             |
| --private_key_label <string>    | Flag to use with sign/import_hsm_key commands.                                                                                                                                                                               |
| --private_key2 <key_le>         | Path to PEM formatted private key to be used by the sign command                                                                                                                                                             |
| -qq                             | Run a quick query. When specied, int will not perform full image integrity checks during the query operation. This may shorten execution time when running over slow interfaces (e.g., I2C, MTUSB-1). Commands aected: query |
| -s[ilent]                       | Do not print burn progress yer. Commands aected: burn                                                                                                                                                                        |
| -striped_image                  | Use this ag to indicate that the given image le is in a "striped image" format. Commands aected: query verify                                                                                                                |
| -uid <UID>                      | 5th Generation (Group II) devices only. Derive and set the device's base UID. GUIDs and MACs are derived from the given base UID according to NVIDIA Methodologies. Commands aected: burn, sg                                |
| -use_dev_rom                    | Save the ROM which exists in the device (FS3 and FS4 image only). Commands aected: burn                                                                                                                                      |

| --use_fw                  | Access to ash using FW (ConnectX-3/ConnectX-3 Pro device only). Commands aected: all            |
|---------------------------|-------------------------------------------------------------------------------------------------|
| -use_image_guids          | Burn (guids/uids/macs) as appears in the given image. Commands aected: burn                     |
| -use_image_ps             | Burn vsd as appears in the given image - do not keep existing VSD on ash. Commands aected: burn |
| -use_image_rom            | Do not save the ROM which exists in the device. Commands aected: burn                           |
| --user_password <string>  | Flag to use with HSM HW for encryption operations.                                              |
| -v                        | Version info.                                                                                   |
| -vsd <string>             | Write this string, of up to 208 characters, to VSD when burn.                                   |
| -y[es]                    | Non interactive mode - assume answer "yes" to all questions. Commands aected: all               |
| --linkx                   | Burn or query the cable device connected to the host.                                           |
| --aws_hsm                 | Flag for the rsa_sign command                                                                   |
| --cert_chain_index        | Use this ag to specify the certicate location. The acceptable values are 0-7 (default - 0).     |
| --i2c_secondary <address> | Change the I 2 C secondary address.                                                             |
| --run_module_image        | Use this ag to switch FW banks on the module. By default, the command is not performed.         |
| -- commit_module_image    | Use this ag to switch committed bank on the module. By default, the command is not performed.   |

<!-- image -->

## Note

The -mac and -macs options are applicable only to NVIDIA Ethernet adapter and switch devices.

<!-- image -->

## Note

When accessing SwitchX via I 2 C or PCI, the -override\_cache\_replacement ag must be set.

## Command Parameters

The int utility commands are:

## Common Firmware Update and Query

| b[urn]          | Burn ash                                                                                                  |
|-----------------|-----------------------------------------------------------------------------------------------------------|
| q[uery] [full]  | Query misc. ash/rmware characteristics, use "full" to get more information.                               |
| v[erify]        | Verify entire ash                                                                                         |
| swreset         | SW reset the target unmanaged switch device. This command is supported only in the In-Band access method. |
| sign_with _hmac | Sign image with HMAC.                                                                                     |

## Expansion ROM Update:

| brom <ROM-le>   | Burn the specied ROM le on the ash.   |
|-----------------|---------------------------------------|
| drom            | Remove the ROM section from the ash.  |
| rrom <out-le>   | Read the ROM section from the ash.    |
| qrom            | Query ROM in a given image.           |

## Initial Burn, Production:

| bb   | Burn Block - Burns the given image as is. No checks are done. Note: The MFT 'bb' option is an advanced ag used ONLY for production ows. It is NOT recommend to use it, as it can cause unrecoverable rmware burning failures.   |
|------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

|                                                       | Note: FwBurnBlock is not supported any longer in FS3 and up images.   |
|-------------------------------------------------------|-----------------------------------------------------------------------|
| sg [guids_num= <num> step_size=<size>] &#124; [nocrc] | Set GUIDs.                                                            |
| set_vpd [vpd le]                                      | Set read-only VPD (For FS3 image only).                               |
| smg [guids_num= <num> step_size=<size>]               | Set manufacture GUIDs (For FS3 image only).                           |
| sv                                                    | Set the VSD.                                                          |

## Misc Firmware Image Operations

| ri <out-le>                                                            | Read the fw image on the ash.                                           |
|------------------------------------------------------------------------|-------------------------------------------------------------------------|
| dc [out-le]                                                            | Dump Conguration: print fw conguration le for the given image.          |
| dh [out-le]                                                            | Dump Hash: print hash le for the given image.                           |
| checksum&#124;cs                                                       | Perform MD5 checksum on rmware.                                         |
| timestamp&#124;ts <set&#124;query&#124;reset> [timestamp] [FW version] | Set/query/reset rmware timestamp.                                       |
| cache_image&#124;ci                                                    | Cache FW image (Windows only).                                          |
| sign                                                                   | Sign rmware image le                                                    |
| rsa_sign                                                               | Sign rmware image le with RSA                                           |
| set_public_keys [public key binary le]                                 | Set Public Keys (For FS3/FS4 image only).                               |
| set_forbidden_versions [forbidden versions]                            | Set Forbidden Versions (For FS3/FS4 image only).                        |
| import_hsm_key                                                         | This command allows to import the private and public key to the HSM HW. |
| export_public_key                                                      | This command extracts the public key from given BIN le or from PEM le.  |

## Hardware Access Key:

| set_key [key]                         | Set/Update the HW access key which is used to enable/disable access to HW. The key can be provided in the command line or interactively typed after the command is given. NOTE: The new key is activated only after the device is reset.   |
|---------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| hw_access <enable&#124;disable> [key] | Enable/disable the access to the HW. The key can be provided in the command line or interactively typed after the command is given.                                                                                                        |

## Low Level Flash Operations:

| hw query                      | Query HW info and ash attributes.              |
|-------------------------------|------------------------------------------------|
| e[rase] <addr>                | Erase sector                                   |
| rw <addr>                     | Read one dword from ash                        |
| ww <addr> < data>             | Write one dword to ash                         |
| wwne <addr>                   | Write one dword to ash without sector erase    |
| wb <data-le> <addr>           | Write a data block to ash                      |
| wbne <addr> <size> <data ...> | Write a data block to ash without sector erase |
| rb <addr> <size> [out-le]     | Read a data block from ash                     |

## Return Values:

|   Value | Description                                                                                                                                     |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------|
|       0 | Successful completion                                                                                                                           |
|       1 | An error has occurred                                                                                                                           |
|       7 | For the burn command - The option of burning new rmware was not chosen by the user when prompted. Thus, the rmware burning process was aborted. |

<!-- image -->

Note The following commands are non-failsafe when performed on a 5th generation (Group II) device: sg, smg, sv and set\_vpd .

<!-- image -->

## Note

Manufacture GUIDs are similar to GUIDs. However, they are located in the protected area of the ash and set during production. By default, rmware will use GUIDs unless specied otherwise during production.

## Burning a Firmware Image

The int utility enables you to burn the Flash from a binary image.To burn the entire Flash from a raw binary image, use the following command line:

```
# flint -d <device> -i <fw-file> [-guid <GUID> | -guids < 4 GUIDS> | -mac <MAC> | -macs < 2 MACs>] burn
```

## where:

| devi ce   | Device on which the ash is burned.                                                                                                                                                                                                                                                                                                                                                               |
|-----------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| fw- le    | Binary rmware le.                                                                                                                                                                                                                                                                                                                                                                                |
| GUI D(s)  | Optional, for InniBand adapters and 4th generation (Group I) switches. One or four GUIDs. If 4 GUIDS are provided (-guids ag), they will be assigned as node, Port 1, Port 2 and sys- tem image GUIDs, respectively. If only one GUID is provided (-guid ag), it will be assigned as node GUID. Its values +1, +2 and +3 will be assigned as Port 1, Port 2 and system image GUID, respectively. |

MA C(s)

- If no -guid/-guids ag is provided, the current GUIDs will be preserved on the device.

NOTE: For 4th generation (Group I), four GUIDs must be specied but Ports 1 and 2 GUIDs are ignored and should be set to 0.

NOTE: A GUID is a 16-digit hexadecimal number. If less than 16 digits are provided, leading zeros will be inserted.

Optional, for Ethernet and InniBand adapters and switches.

- If 2 MACs are provided (-macs ag), they will be assigned to Port 1 and Port 2, respectively.
- If only one MAC is provided (-mac ag), it will be assigned to Port 1; MAC+1 will be assigned to Port 2.
- If no -mac/-macs ag is provided, the current LIDs will be preserved on the device.

NOTE: A MAC is a 12-digit hexadecimal number. If less than 12 digits are provided, leading zeros will be inserted.

## To burn a rmware image:

1. Update the rmware on the device, keeping the current GUIDs and VSD. (Note: This is the common way to use the tool.)
2. Update the rmware on the device, specifying the GUIDs to burn.
3. Update the rmware on the device, specifying the MACs to burn.

```
# flint -d /dev/mst/mt4099_pci_cr0 -i fw4099 -2_42_5000-MCX354A-FCB_A2.bin burn
```

```
-2_42_5000-
```

```
# flint -d /dev/mst/mt4099_pci_cr0 -i fw4099 MCX354A-FCB_A2.bin -guid 1234567deadbeef burn
```

```
# flint -d /dev/mst/mt4099_pci_cr0 -i fw4099 -2_42_5000-
```

```
MCX354A-FCB_A2.bin -mac 1234567deadbeef burn
```

4. Burn the image on a blank Flash device. This means that no GUIDs are currently burnt on the device, therefore they must be supplied (with -guid/-guids) by the burning command. Moreover, the burn process cannot be failsafe when burning a blank Flash, therefore the -nofs ag must be specied.
5. Read FW from the device and save it as an image le.
6. MT58100 SwitchX switch:

```
burn# flint -d /dev/mst/mt4099_pci_cr0 -i fw4099 -2_42_5000-MCX354A-FCB_A2.bin -nofs -guid 12345678 burn
```

```
# flint -d /dev/mst/mt4099_pci_cr0 ri Flash_Image_Copy.bin
```

Burn the image on a blank Flash device. Meaning, no GUIDs/MACs are currently burnt on the device, therefore they must be supplied (with -guid/-guids and -mac/macs) by the burning command. Moreover, the burn process cannot be failsafe when burning a blank Flash, therefore the -nofs ag must be specied.

# flint -d /dev/mst/mtusb1 -i /tmp/fw-sx.bin -nofs -guids 000002c900002100 0 0 000002c900002100 -macs 0002c9002100 0002c9002101 b

7. MT58100 SwitchX switch inband rmware update:

```
# flint -d lid0x18
```

```
-i /tmp/fw-sx.bin b
```

## Burning the MFA2 Images

Burning the MFA2 images enables the user to extract (i.e. unzip) 4MB images from MFA2 archive that matches the device type and device PSID. If there are more than one matching images, the user may use the --latest\_fw ag and burn the latest rmware, or choose the required image from the user menu.

<!-- image -->

## Note

The device ash MUST have all relevant device information (signatures, PSID, VPD, DEV\_INFO, MFG\_INFO, etc.) valid since MFA2 format does not have that information and without the burn process will fail.

```
flint -d <device> -i <mfa2 file> --psid <PSID string> (optionally) --latest_fw (optionally) -silent (optionally) b (or burn)
```

## Burning the MFA2 Images when the Device Includes a Valid Image

In this scenario, the user may (optional) provide a '-psid' ag and extract from the MFA2 archive the image that matches this ag, and this way actually change the PSID on the device.

## Burning the MFA2 Images when in Live Fish Mode

In this scenario, the user must provide a '-psid' ag and extract from the MFA2 archive the image that matches this ag, and this way actually change the PSID on the device.

## Cable Firmware Update (In-Field-Firmware-Update)

<!-- image -->

## Note

This capability is supported only in NVIDIA Quantum switch systems and hosts with NVIDIA ConnectX-6 adapter cards.

The In-Field-Firmware-Update (IFFU) tool works via the switches/NICs in the datacenters and is intended for remote control. The tool is used to update cables transceivers' rmware.

Optical Cables and Transceivers are active network components which run rmware, and as any component running rmware, the ability to update rmware is mandatory. Transceiver rmware update is a system ow which requires the following elements:

- Tool/Manager which will perform the rmware update
- Switch/NIC rmware management used as a middleman between the Manager and the cable transceiver
- Transceiver rmware: target for upgrade

The gure below shows the tool/manager which runs on a remotely controlled host or (in case of managed switches) on a switch, shown as 'Device'.

The manager can query the transceivers type and the current running rmware to understand if an update is required. When an update is required, the manager can apply set of commands that will send the remote host device a new rmware images for the specic transceiver(s) and activate a rmware update ow. The set of commands is dened with low level primitives to support full exibility for the user. High level script can be applied on top of the manager and allow system wide update.

<!-- image -->

<!-- image -->

## Note

The update of modules/AOCs connected to switches is done over InniBand (inband) PRM registries. Whereas, the update of modules connected to NICs is done over MCC (RegAccess) on the host.

Inband connection implies that unmanaged switches like QM8790 support IFFU.

Each device (NIC, Switch) can update only the modules connected directly to it, not the far end. Updating the far end transceiver/end of the AOC requires the same operation to be done at the far end switch(es).

The Tool/Manager host must have MST rev. 4.16.00 or later installed.

Remote control from outside the cluster (data center) requires access to the host being used as Tool/Manager. When the cluster has many switches, multiple hosts may be engaged in the upgrade process. The host(s) can be remotely controlled via VNC access.

## Firmware Burning Across a Cluster (Data Center)

The IFFU function described below works on one switch. Cluster-wide rmware updating is done by use of a script which initiates the update procedure in multiple switches in parallel by initiating an instance of the int command for each switch. In large clusters the script can be executed on multiple hosts, each handling a dierent part of the cluster.

## Cable Burn Command

# flint -d &lt;device&gt; --linkx &lt;flags&gt; &lt;commands&gt;

## where:

## Flags:

| <device>                                                              | The name of the target switch (one only).                                  |
|-----------------------------------------------------------------------|----------------------------------------------------------------------------|
| downstream_device_i d_start_index <downstream_device_ id_start_index> | The port number of the rst LinkX cable/transceiver. (min. port number = 1) |

| -- num_of_downstream_ devices <num_of_downstrea m_devices>   | the number of cables/transceivers to burn. They are burnt sequentially.                                                                                                                                                          |
|--------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| --linkx_auto_update                                          | Use this ag to burn all supported cables/transceivers connected to the switch.                                                                                                                                                   |
| --download_transfer                                          | Use this ag to perform download and transfer of all cable data for cables. Download and transfer are not performed by default. This ag is only relevant for cable components.                                                    |
| --activate                                                   | Use this ag to apply the activation of the new rmware in the updated devices. Activation is not performed by default.                                                                                                            |
| --activate_delay_sec <timeout in seconds>                    | Use this ag to activate all cable devices connected to host with delay, acceptable values are between 0 and 255 (default - 1, immediately). Important: 'activate' ag must be set. This ag is relevant only for cable components. |
| --i <image>                                                  | 'i' indicates 'binary Image' followed by the path and le name of the bin le to download into the cable/transceiver.                                                                                                              |
| -- downstream_device_i ds <list of ports>                    | Use this ag to specify the LNKX ports to perform query. List must be only comma-separated numbers, without spaces                                                                                                                |

## Commands:

| b[urn]   | Burn ash                                |
|----------|-----------------------------------------|
| q[uery]  | Query misc. ash/rmware characteristics. |

## Updating the Firmware

Burning a rmware cable transceiver connected to the host (NIC or switch) is done using the "int" tool. To do so, the user should use the "-linkx" ag.

Firmware can be burnt in follow one of the methods:

## Burn with Auto-update:

1. Transfer the data from the host.

```
# flint -d <device> --linkx --linkx_auto_update --download_transfer -i <image> b
```

## Example:

```
# flint -d lid2 --linkx --linkx_auto_update --download_transfer -i image.bin b
```

2. Activate the rmware.

```
# flint -d <device> --linkx --linkx_auto_update --activate b
```

## Note

The int "--activate" ag behavior is changed to include a minimal delay of 1 second to avoid disconnections if the connected port is being activated. To use the "legacy" activation ow, use the "--activate\_delay\_sec 0" command.

## Example:

```
# flint -d lid2 --linkx --linkx_auto_update --activate b
```

## Activate with delay Example:

```
# flint -d lid2 --linkx --linkx_auto_update --activate --activate_delay_sec 10 b
```

## Transfer and Activate Example:

```
# flint -d lid2 --linkx --linkx_auto_update --download_transfer --activate -i image.bin b
```

<!-- image -->

## Warning

Burning all cables in an unmanaged switch in one operation is risky. If the cables do not link up after the update, you lose connection to the switch - permanently.

Burn half of the cables, check that they come up after burning, then burn the other half.

## Burning multiple cables in the switch using the 'Range':

1. Transfer the data from the host.
2. Activate the rmware.

```
# flint -d <device> --linkx --downstream_device_id_start_index <index> --num_of_downstream_devices <number> --download_transfer -i <image> b
```

```
# flint -d <device> --linkx --downstream_device_id_start_index <index> --num_of_downstream_devices <number> --activate b
```

## Example of Download Transfer with Activation, range indices is 10 to 16:

```
# flint -d lid2 --linkx --downstream_device_id_start_index 10 --num_of_downstream_devices 6 download_transfer --activate -i image.bin b
```

This will update 6 AOCs/Transceivers starting from port 10, i.e. all ports in the range 10…15.

## Note

You cannot 'overburn' the same rmware version into a transceiver/AOC as the one already installed. This is to prevent wasting time re-burning transceivers in a large cluster. If you try to burn the existing FW version, the command responds:

Cable burn failed, error is LinkX downstream transfer failed for device index i

## Example of successful update of 1 AOC:

```
-I- Downloading FW ... FSMST_INITIALIZE -   OK Writing COMPID_LINKX component -   OK FSMST_LOCKED -   OK
```

```
FSMST_DOWNSTREAM_DEVICE_TRANSFER -   OK
```

```
FSMST_LOCKED -   OK Please wait while activating the transceiver(s) FW ... FSMST_ACTIVATE -   OK..] -I- Cable burn finished successfully.
```

<!-- image -->

## Note

Downloading and burning takes approx. 1½ minute + activation ½ minute for one cable. The time for multiple cables depends on which ports they are plugged into.

## Cable Burn Command Running CMIS Firmware Upgrade Flow for Supported Cables

The int tool is able to burn rmware packages on CMIS compliant cables that support the CDB rmware update procedure.

```
# flint --device <mst cable device> [--image <image>] [flags] burn
```

Where:

Where:

| -- module_password     | Optional, module password to enable locked operations.                                                                         |
|------------------------|--------------------------------------------------------------------------------------------------------------------------------|
| -- module_vendor_d ata | Optional, path to vendor data le in case it is not a part of the rmware image le.                                              |
| --activate             | Optional, run and commit the burned image. Use without the '--image" ag to try to perform run and commit commands if possible. |

## Querying Firmware Version from an Image

Querying a cable image for rmware version is done using the "int" tool.

```
# flint -i <fw file> q
```

## Querying Vendor Specic Firmware Information from a NVIDIA AOC / Transceiver

Querying a rmware cable transceiver is done using the "int" tool.

## Note

In case the Vendor Specic query command is not support by the rmware, it will run the CMIS standard query implemented by the rmware.

```
# flint -d <cable device> q
```

## Querying Firmware Information from an AOC / Transceiver

Querying a rmware cable transceiver connected to the host (NIC or switch) is done using the "int" tool. To do so, the user should use the "-linkx" ag.

```
# flint -d <device> --linkx --downstream_device_ids <ids> [--output_file <file_name>] q
```

## Query ports 1,2,5 Example:

```
# flint -d <device> --linkx --downstream_device_ids 1 , 2 , 5 q
```

The system responds with information about the rmware version loaded into the transceivers.

The rmware version of all cables plugged into ports 1…40 of a switch with lid #nn can alternatively be checked with the mlxlink command:

```
# for i in { 1 .. 40 }; do echo $i; mlxlink -d lid-nn -p $i -m | grep 'Part\|FW' ; done
```

## Checking successful burning and operation - Example:

It is essential to check that the links come up AFTER the cable FW is updated and reactivated. This can be done as follows:

```
# for i in { 36 .. 40 }; do echo $i; mlxlink -d lid-nn -p $i -m | grep 'Part\|FW\|State' ; done
```

The 'State' parameter was added to the query. The response has the following format (example):

```
# 36 State                           : Active Vendor Part Number              : MFS1S00-H010 FW Version                      : 38.100 . 59
```

37

State                           : Active

Vendor Part Number              : MFS1S00-H010

FW Version                      :

38.100 . 59

38

State                           : Active

Vendor Part Number              : MFS1S00-H010

FW Version                      :

38.100 . 59

39

State                           : Active

Vendor Part Number              : MFS1S00-H010

FW Version                      :

38.100 . 59

40

State                           : Active

Vendor Part Number              : MFS1S00-H010

FW Version                      :

38.100 . 59

## Querying the Firmware Image

To query the FW image on a device, use the following command line:

# flint -d &lt;device&gt; q

To query the FW image in a le, use the following command line:

# flint -i &lt;image file&gt; q

## where:

| device   | Device on which the query is run.   |
|----------|-------------------------------------|
| image le | Image le on which the query is run. |

## Examples:

- Query the FW on the device.

# flint -d /dev/mst/mt4099\_pci\_cr0 query

- Query the FW image le.

# flint -i 25408-2\_42\_5000-MCX354A-FCB\_A2.bin query

- Security Attributes eld in Query output:

This eld lists the security attributes of the device's rmware, where:

- Secure-fw: This attribute indicates that this binary/device supports securermware-updates. It means that only ocially signed binaries can be loaded to the device from the host, and that the current binary is signed.
- Signed-fw: This attribute indicates that that this binary is signed and that the device can verify digital signatures of new updates. However, unlike, secure-fw, there might still be methods to upload unsigned binaries to the device from the host.
- debug: This attribute indicate that this binary is (or this device runs) a debugversion. Debug versions are custom made for specic data-centers or labs, and can only be installed after a corresponding debug-fw token is pushed to the device. The debug-fw-token, which is digitally signed, includes a list of the target devices MAC addresses.
- dev: This attribute indicates that the rmware is signed with development (test) key.

- Default Update Method" eld in Query Full output:{This eld reect the method which int will use in order to update the device. The user can enforce a dierent method using the -no\_fw\_ctrl or the -ocr ags.The default methods are:
- Legacy: int will use the low level ash access registers.
- fw\_ctrl: int will operate the 'rmware component update' state machine.
- Secure-boot attributes
- Secure-boot : This attribute indicates if the device supports secure-boot
- Life-cycle : This attribute indicates the current status of secure-boot
- Security-version:
- For query on image: This attribute indicates the security-version of the image.
- For query on device:
- 'EFUSE security version': Indicates the security version of the device
- 'Image security version': Indicates the security version of the image on the ash
- Programming method: Indicates when the boot will program the 'EFUSE security version' to be aligned with the 'image security version'.

## Verifying the Firmware Image

To verify the FW image on the Flash, use the following command line:

# flint -d &lt;device&gt; verify

To verify the FW image in a le, use the following command line:

# flint -i &lt;image file&gt; v

where:

device

Flash device to verify.

| device   | Flash device to verify.   |
|----------|---------------------------|

image le

## Examples:

# flint -d /dev/mst/mt4099\_pci\_cr0 v

# flint -i ./image\_file.bin verify

## Comparing the Binary Image

Binary comparison of the rmware image enables the user to verify that a given rmware image contains the image that matches the given device.

<!-- image -->

- Note

Since ConnectX-4/ConnectX-4 Lx devices have iTOC (image specic) and dTOC (device specic) sections at the beginning of the device ash, and the MFA2 archive does not have the dTOC information by its denition, the binary comparison will ignore the device specic sections on the device.

#flint -d &lt;device&gt; -i &lt;fw image&gt; --silent (optional) bc (or binary\_compare)

## The Verify Command on Encrypted Flash/Image

<!-- image -->

The int tool supports the verify command on encrypted ash/image, as follows:

Image le to verify.

- When both the device and the image are given the verify command: verifying encrypted ash, the int tool will execute binary-compare between the ash and the given image (the image is expected to be the one burnt on the device). In case of a device in recovery mode, the verify action is applicable before transcoding.
- When an encrypted device/image is given the verify command: only DTOC CRCs will be veried. In case a device is given, the verify is applicable in recovery mode only.

## Performing Checksum Calculation on Image/Device

The int utility allows performing an MD5 checksum on the non-persistent sections of the rmware image. For example: the sections that are changed when performing a rmware upgrade.

To perform a checksum on the ash, run the following command line:

# int -d &lt;mst device&gt; checksumTo perform a checksum on a rmware image, run the following command line:

# int -i &lt;image le&gt; checksumwhere:

| device   | Flash device to verify.   |
|----------|---------------------------|
| image le | Image le to verify.       |

Examples:

int -i fw-ConnectX4Lx.bin checksum -I- Calculating Checksum ... Checksum: 68ddae6bfe42f87f09084f3f468a35c6

flint -d /dev/mst/mt4117\_pciconf0 cs

- -I- Calculating Checksum ...

Checksum: 68ddae6bfe42f87f09084f3f468a35c6

## Managing an Expansion ROM Image

To burn an Expansion ROM image, run the following command:

# flint -d &lt;mst device&gt; brom &lt;image name&gt;.mrom

The 'brom' command installs the ROM image on the ash device or replaces an already existing one.

## Example:

```
# flint -d /dev/mst/mt4099_pci_cr0 brom example.mrom Current ROM info on flash: N/A New ROM info: type=PXE version=3.5.305 cpu=AMD64 Burning ROM image - OK Restoring signature - OK # To read an expansion ROM image to a le, run the following command: # flint -d <mst device> rrom <image name>.rom Example: # flint -d /dev/mst/mt4099_pci_cr0 rromexample.mrom # flint -d /dev/mst/mt4099_pci_cr0 q Image type:     FS2 FW Version:     2.42.5000 FW Release Date: 4.5.2017 Rom Info: type=PXE version=3.5.305 cpu=AMD64 Device ID:   4099 Description:  Node             Port1            Port2            Sys image GUIDs:        f45214030001b8a0 f45214030001b8a1 f45214030001b8a2 f45214030001b8a3 MACs:                          f4521401b8a1     f4521401b8a2 VSD:
```

```
PSID:         MT_1090120019 # To remove the expansion ROM, run the following command: # flint -d <mst device> drom Examples: # flint -d /dev/mst/mt4099_pci_cr0 drom
```

Removing ROM image  - OK

Restoring signature - OK

## Setting GUIDs and MACs

To set GUIDs/MACs/UID for the given device, use the 'sg' (set guids) command with the guid(s), -uid and/or -mac(s) ags.

## 4th Generation (Group I) Devices

On 4th generation/Group I devices, the 'sg' command can operate on both the image le and the image on the ash. When running the 'sg' command on an image on the ash, if the GUIDs/MACs/UIDs in the image are non-blank, the int will re-burn the current image using the given GUIDs/MACs/UIDs.

1. Change the GUIDs/MACs on a device:

```
# flint -d /dev/mst/mt4099_pci_cr0 q -W- Running quick query - Skipping full image integrity checks. Image type:      FS2 FW Version:      2.42.5000 FW Release Date: 4.5.2017 Device ID:       4099 Description:     Node             Port1            Port2           Sys image
```

GUIDs:           f45214030001b8a0 f45214030001b8a1 f45214030001b8a2 f45214030001b8a3 MACs:                                 f4521401b8a1     f4521401b8a2 VSD: PSID:            MT\_1090120019 # flint -d /dev/mst/mt4099\_pci\_cr0 -guid 0x452140300abadaba -mac 0x300abadaba sg -W- GUIDs are already set, re-burining image with the new GUIDs ... You are about to change the Guids/Macs/Uids on the device: New Values         Current Values Node GUID:        452140300abadaba   f45214030001b8a0 Port1 GUID:       452140300abadabb   f45214030001b8a1 Port2 GUID:       452140300abadabc   f45214030001b8a2 Sys.Image GUID:   452140300abadabd   f45214030001b8a3 Port1 MAC:            00300abadaba       f4521401b8a1 Port2 MAC:            00300abadabb       f4521401b8a2 Do you want to continue ? (y/n) [n] : y Burning FS2 FW image without signatures - OK Restoring signature - OK # flint -d /dev/mst/mt4099\_pci\_cr0 q Image type:      FS2 FW Version:      2.31.5050 FW Release Date: 4.5.2014 Device ID:       4099 Description:     Node             Port1            Port2            Sys image GUIDs:           452140300abadaba 452140300abadabb 452140300abadabc 452140300abadabd

MACs:                                 00300abadaba     00300abadabb

VSD:

PSID:            MT\_1090120019

## 2. Change the GUIDs/MACs on an image le:

# flint -i /tmp/image.bin q

Image type:      fs2

FW Version:      2.31.5050

FW Release Date: 4.5.2014

Device ID:       4099

Description:     Node             Port1            Port2            Sys image

GUIDs:           f45214030001b8a0 f45214030001b8a1 f45214030001b8a2 f45214030001b8a3

MACs:                                 00300abadaba     00300abadabb

VSD:

PSID:            MT\_1090120019

# flint -i /tmp/image.bin -guid 0002c9000abcdef0 -mac 02c90abcdef0 sg

You are about to change the Guids/Macs/Uids on the device:

New Values         Current Values

Node GUID:      0002c9000abcdef0   f45214030001b8a0

Port1 GUID:     0002c9000abcdef1   f45214030001b8a1

Port2 GUID:     0002c9000abcdef2   f45214030001b8a2

Sys.Image GUID: 0002c9000abcdef3   f45214030001b8a3

Port1 MAC:          02c90abcdef0       00300abadaba

Port2 MAC:          02c90abcdef1       00300abadabb

Do you want to continue ? (y/n) [n] : y

```
Restoring signature - OK# flint -i /tmp/image.bin q Image type:      FS2 FW Version:      2.31.5050 FW Release Date: 4.5.2014 Device ID:       4099 Description: Node             Port1            Port2            Sys image GUIDs:       0002c9000abcdef0 0002c9000abcdef1 0002c9000abcdef2 0002c9000abcdef3 MACs:                             02c90abcdef0     02c90abcdef1 VSD: PSID:            MT_1090120019
```

## 5th Generation (Group II) Devices

On 5th Generation (Group II) devices, the 'sg' command can operate on both the image le and the image on the ash. When running the 'sg' command on an image on the ash, -uid ag must be specied. For ConnectX-4, -guid/-mac ags can be specied. By default, 8 GUIDs will be assigned for each port starting from base, base+1 up until base+7 for port 1 and base+8 up until base+15 for port 2.

To change the step size and the number of GUIDs per port, specify guids\_num=&lt;num&gt; step\_size=&lt;size&gt; to the sg command.

## 1. Change GUIDs for device:

```
# flint -d /dev/mst/mt4113_pciconf0 q Image type:      FS3 FW Version:      10.10.3000 FW Release Date: 29.4.2014 Description:     UID                GuidsNumber   Step Base GUID1:      0002c903002ef500   8             1 Base GUID2:      0002c903002ef508   8             1
```

```
Base MAC1:       0002c92ef500       8             1 Base MAC2:       0002c92ef508       8             1 Image VSD: Device VSD: VSD PSID:            MT_1240110019 # flint -d /dev/mst/mt4113_pciconf0 -uid 0002c123456abcd -ocr sg -W- Firmware flash cache access is enabled. Running in this mode may cause the firmware to hang. Updating GUID section - OK Updating ITOC section - OK Restoring signature   - OK # flint -d /dev/mst/mt4113_pciconf0 q Image type:      FS3 FW Version:      10.10.3000 FW Release Date: 29.4.2014 Description:     UID               GuidsNumber   Step Base GUID1:      00002c123456abcd  8             1 Orig Base GUID1: 0002c903002ef500  8             1 Base GUID2:      00002c123456abd5  8             1 Orig Base GUID2: 0002c903002ef508  8             1 Base MAC1:       00002c56abcd      8             1 Orig Base MAC1:  0002c92ef500      8             1 Base MAC2:       00002c56abd5      8             1 Orig Base MAC2:  0002c92ef508      8             1 Image VSD:
```

Device VSD:      VSD

PSID:           MT\_1240110019

<!-- image -->

## Note

Orig Base GUID/MAC refers to the GUIDs/MACs located in the MFG(manufacture guids) section of the ash/image.

## 2. Change GUIDS for device (specifying guids\_num and step\_size):

# flint -d /dev/mst/mt4113\_pciconf0 q

Image type:      FS3

FW Version:      10.10.3000

FW Release Date: 29.4.2014

Description:     UID               GuidsNumber  Step

Base GUID1:      0002c903002ef500  8            1

Base GUID2:      0002c903002ef508  8            1

Base MAC1:       0002c92ef500      8            1

Base MAC2:       0002c92ef508      8            1

Image VSD:

Device VSD:      VSD

PSID:            MT\_1240110019

# flint -d /dev/mst/mt4113\_pciconf0 -uid 0000000000000001 -ocr sg guids\_num=2 step\_size=1

-W- Firmware flash cache access is enabled. Running in this mode may cause the firmware to hang.

Updating GUID section - OK

Updating ITOC section - OK

```
Restoring signature   - OK # flint -d /dev/mst/mt4113_pciconf0 q Image type:      FS3 FW Version:      10.10.3000 FW Release Date: 29.4.2014 Description:     UID               GuidsNumber  Step Base GUID1:      0000000000000001  2            1 Base GUID2:      0000000000000003  2            1 Base MAC1:       000000000001      2            1 Orig Base MAC1:  0002c92ef500      8            1 Base MAC2:       000000000003      2            1 Orig Base MAC2:  0002c92ef508      8            1 Image VSD: Device VSD:      VSD
```

```
Orig Base GUID1: 0002c903002ef500  8            1 Orig Base GUID2: 0002c903002ef508  8            1 PSID:            MT_1240110019 3. Change GUIDs for image: # flint -i /tmp/connect-ib.bin q Image type:      FS3 FW Version:      10.10.3000 FW Release Date: 29.4.2014 Description:     UID               GuidsNumber  Step Base GUID1:      0002c903002ef500  8            1
```

```
Base GUID2:      0002c903002ef508  8            1 Base MAC1:       0002c92ef500      8            1 Base MAC2:       0002c92ef508      8            1 Image VSD: Device VSD:      VSD PSID:            MT_1240110019 # flint -i /tmp/connect-ib.bin -uid 000123456abcd sg Updating GUID section - OK Updating ITOC section - OK Restoring signature   - OK # flint -i /tmp/connect-ib.bin q Image type:      FS3 FW Version:      10.10.3000 FW Release Date: 29.4.2014 Description:     UID               GuidsNumber  Step Base GUID1:      000000123456abcd  8            1 Orig Base GUID1: 0002c903002ef500  8            1 Base GUID2:      000000123456abd5  8            1 Orig Base GUID2: 0002c903002ef508  8            1 Base MAC1:       00000056abcd      8            1 Orig Base MAC1:  0002c92ef500      8            1 Base MAC2:       00000056abd5      8            1 Orig Base MAC2:  0002c92ef508      8            1 Image VSD:
```

```
Device VSD:      VSD
```

## PSID:            MT\_1240110019 4. Change GUIDs and MACs for the ConnectX-4 device: # flint -d /dev/mst/mt4115\_pciconf0 -guid e41d2d0300570fc0 -mac 0000e41d2d570fc0 -ocr sg -W- Firmware flash cache access is enabled. Running in this mode may cause the firmware to hang. Updating GUID section - OK Updating ITOC section - OK Restoring signature   - OK # flint -d /dev/mst/mt4115\_pciconf0 q Image type:      FS3 FW Version:      12.0100.5630 FW Release Date: 23.3.2015 Description:     UID                GuidsNumber Base GUID:       e41d2d0300570fc0   4 Base MAC:        e41d2d570fc0       4 Image VSD: Device VSD: PSID:            MT\_2190110032 add note:

GUIDs and MACs can be changed separately on ConnectX4

## Preparing a Binary Firmware Image for Pre-assembly Burning

In some cases, OEMs may prefer to pre-burn the ash before it is assembled on board.To generate an image for pre-burning for 4th generation (Group I) devices, use the mlxburn '-striped\_image' ag. The 'striped image' le layout is identical to the image layout on the ash, hence making it suitable for burning verbatim.When pre-burning, the GUIDs/MACs inside the image should be unique per device. The following are two methods to pre-burn an image. You can choose the best method suitable for your needs.

## Method 1: Pre-burn an Image with Blank GUIDs/MACs

In this method, the image is generated with blank GUIDs and CRCs. The GUIDs are set after the device is assembled using the int "sg" command. To set GUIDs take less than 1 second when running on an image with blank GUIDs (through a PCI device).

<!-- image -->

## Note

A device that is burnt with blank GUIDs/MACs will not boot as a functional network device as long as the GUIDs/MACs are not set.

To pre-burn an image with blank GUIDs/MACs:

1. Generate a striped image with blank GUIDs.
2. Burn the image to a ash using an external burner.
3. (Optional) After assembly, query the image on ash to verify there are no GUIDs on the device.

```
# mlxburn -fw ./fw-ConnectX3-rel.mlx -./MCX354A-FCB_A2-A5.ini -wrimage./fw-ConnectX3-rel.bin -striped_image -blank_guids -I- Generating image ... -I- Image generation completed successfully.
```

```
# flint -d /dev/mst/mt4099_pci_cr0 q Image type:      FS2 FW Version: 2.31 . 5050 FW Release Date: 4.5 . 2014
```

Device ID:

4099

Description: Node             Port1            Port2

Sys image

GUIDs:       ffffffffffffffff ffffffffffffffff

ffffffffffffffff ffffffffffffffff

MACs:                         ffffffffffffffff

ffffffffffffffff

VSD:         n/a

PSID:        MT\_1090120019

- -W- GUIDs/MACs values and their CRC are not set.
4. Set the correct GUIDs. Since the image is with blank GUIDs, this operation takes less than 1 second.

# flint -d /dev/mst/mt4099\_pci\_cr0 -guid 0x0002c9030abcdef0 -mac 0x0002c9bcdef1 sg

5. Query the image on ash to verify that the GUIDs are set correctly.

sg# flint -d /dev/mst/mt4099\_pci\_cr0 q

Image type:      FS2

FW Version:

2.31 . 5050

FW Release Date:

4.5 . 2014

Device ID:

4099

Description:     Node             Port1            Port2

Sys image

GUIDs:           0002c9030abcdef0 0002c9030abcdef1

0002c9030abcdef2 0002c9030abcdef3

MACs:                                 0002c9bcdef1

0002c9bcdef2

VSD:             n/a

## Method 2: Pre-burn an Image with Specic GUIDs/MACs for Each Device

In this method, a 'base' image is generated with arbitrary default GUIDs and then updated with the correct GUIDs for each device.

To pre-burn an image with specic GUIDs/MACs for each device:

1. Generate the base image with arbitrary default GUIDs.
2. Per device, set the device specic GUIDs in the image.
3. (Optional) After assembly, query the image on ash to verify there are no GUIDs on the device.

```
# mlxburn -fw./fw-ConnectX3-rel.mlx -c ./MCX354A-FCB_A2-
```

```
A5.ini -wrimage ./fw-ConnectX3-rel.bin -striped_image
```

```
flint -i ./fw-ConnectX3-rel.bin -guid 0x0002c9030abcdef0 -mac 0x0002c9bcdef1 -striped_image sg
```

```
sg# flint -i ./fw-ConnectX3-rel.bin -striped_image q Image type:      FS2 FW Version: 2.31 . 5050 FW Release Date: 4.5 . 2014 Device ID: 4099 Description:     Node             Port1            Port2 Sys image
```

GUIDs:           0002c9030abcdef0 0002c9030abcdef1

0002c9030abcdef2 0002c9030abcdef3

MACs:                                 0002c9bcdef1

0002c9bcdef2

VSD:             n/a

PSID:            MT\_1090120019

Now the fw-ConnectX3-rel.bin image can be pre-burned to the ash. After the assembly, the device would be fully functional.

## Setting the VSD

To set the vsd for the given image/device (4th generation/Group I), use the sv command with -vsd ag.

## Example:

# flint -d /dev/mst/mt4099\_pci\_cr0 -vsd "MELLANOX" sv

Setting the VSD     - OK

Restoring signature - OK

```
# flint -d /dev/mst/mt4099_pci_cr0 q Image type:      FS2 FW Version: 2.31 . 5050 FW Release Date: 4.5 . 2014 Device ID: 4099 Description:     Node             Port1            Port2 Sys image GUIDs:           f45214030001b8a0 f45214030001b8a1 f45214030001b8a2 f45214030001b8a3 MACs:                                 00300abadaba 00300abadabb VSD:             MELLANOX
```

## Disabling/Enabling Access to the Hardware

The secure host feature enables ConnectX family devices to block access to its internal hardware registers. The hardware access in this mode is allowed only if a correct 64 bits key is provided.

<!-- image -->

## Note

The secure host feature requires a MLNX\_OFED driver installed on the machine.

## 4th Generation Devices

To disable/enable access to the hardware:

1. Set the key:

```
# flint -d /dev/mst/mt4099_pci_cr0 set_key Setting the HW Key - OK Restoring signature - OK
```

<!-- image -->

## Note

A driver restart is required to activate the new key.

```
22062011
```

## 2. Access the HW while HW access is disabled:

```
# flint -d /dev/mst/mt4099_pci_cr0 q on the device. E- Run "flint -d /dev/mst/mt4099_pci_cr0 hw_access enable"
```

```
E- Cannot open /dev/mst/mt4099_pci_cr0: HW access is disabled in order to enable HW access.
```

## 3. Enable HW access:

```
# flint -d /dev/mst/mt4099_pci_cr0 hw_access enable
```

```
Enter Key: ********
```

## 4. Disable HW access:

# flint -d /dev/mst/mt4099\_pci\_cr0 hw\_access disable

<!-- image -->

## Warning

WARNING:

1. Once a hardware access key is set, the hardware can be accessed only after the correct key is provided.
2. If a key is lost, there is no way to recover it using the tool. The only way to recover from a lost key is to:
- Connect the ash-not-present jumper on the card
- Boot in "ash recovery" mode
- Re-burn FW

Or

- Re-set the HW access key

For further details, please refer to Secure Host.

## 5th Generation Devices

Secure Host can be enabled on 5th generation devices in one of the following manners:

1. Set the key:
2. Disable HW access:

```
# flint -d /dev/mst/mt4115_pciconf0 set_key 18022018 -I- Secure Host was enabled successfully on the device.
```

# flint -d /dev/mst/mt4115\_pciconf0 hw\_access disable 18022018 -I- Secure Host was enabled successfully on the device.

If the key was not provided in the command line, an interactive shell will ask for it, and verifying it:

```
# flint -d /dev/mst/mt4115_pciconf0 set_key Enter Key : ******** Verify Key : ******** -I- Secure Host was enabled successfully on the device.
```

1. Disable the Secure Host (Enable HW access):

# flint -d /dev/mst/mt4115\_pciconf0 hw\_access enable 18022018

- -I- The Secure Host was disabled successfully on the device. And the same as previous, providing the key can be done in interactive shell:
- -I- The Secure Host was disabled successfully on the device.

```
# flint -d /dev/mst/mt4115_pciconf0 hw_access enable Enter Key : ********
```

## Flash Operations

## Reading a Word from Flash

To read one dword from Flash memory, use the following command line:

```
# flint -d <device> rw addr
```

where:

| device   | The device the dword is read from.   |
|----------|--------------------------------------|
| addr     | The address of the word to read.     |

## Example:

```
# flint -d /dev/mst/mt4099_pci_cr0 rw 0x20
```

## Writing a dword to Flash

To write one dword to Flash memory, use the following command line:

```
# flint -d <device> ww addr data
```

where:

| device   | The device the dword is written to.   |
|----------|---------------------------------------|
| addr     | The address of the word to write.     |
| data     | The value of the word.                |

## Example:

```
# flint -d /dev/mst/mt4099_pci_cr0 ww 0x10008 0x5a445a44
```

## Writing a dword to Flash Without Sector Erase

To write one dword to Flash memory without sector erase , use the following command line:

```
# flint -d <device> wwne addr data
```

where:

| device   | The device the dword is written to..   |
|----------|----------------------------------------|
| addr     | The address of the word to write.      |
| data     | The value of the word.                 |

## Example:

```
# flint -d /dev/mst/mt4099_pci_cr0 wwne 0x10008 0x5a445a44
```

Note that the result may be dependent on the Flash type. Usually, bitwise and between the specied word and the previous Flash contents will be written to the specied address.

## Erasing a Sector

To erase a sector that contains a specied address, use the following command line:

```
# flint -d <device> e addr
```

where:

| device   | The device the dword is erased from.                        |
|----------|-------------------------------------------------------------|
| addr     | The address of a word in the sector that you want to erase. |

Example:

```
# flint -d /dev/mst/mtusb1 e 0x1000
```

## Querying Flash Parameters

To query ash parameters use the following command line:

```
# flint -d <device> [-ocr] hw query
```

where:

device

Example:

```
# flint -d /dev/mst/mt4115_pciconf0 hw query
```

The device to query.

## Firmware Timestamping for MultiHost Environment

In a multi-host environment, every host can upgrade the NIC rmware. All hosts are treated equally and there is no designated host. Hence, there can be situations where one host will try to upgrade the rmware and another will try to downgrade; which may lead to two or more unnecessary server reboots. In order to avoid such situations, the administrator can add a timestamp to the rmware they want to upgrade to. Attempts to burn a rmware image with a timestamp value that is lower than the current rmware timestamp will fail.

<!-- image -->

## Note

Firmware timestamping can be used on Connect-IB/ConnectX4/ConnectX-4 Lx HCAs for controlling the rmware upgrade/downgrade ow.

## Setting a Timestamp on Image

In order to set a timestamp on an image, run:

```
# flint -i ./fw4115
```

<!-- image -->

## Note

The user can either specify a combined date and time timestamp in UTC which conforms to ISO 8601, or let the tool use the machine's time for the timestamp.

```
.bin timestamp set [UTC time]
```

## Querying a Timestamp on Image

To view the timestamp that was set on the device, run:

```
# flint -d /dev/mst/mt4115_pciconf0 timestamp query Current timestamp    : N/A. No valid timestamp found
```

```
Next timestamp       : 2015 - 12 -21T10: 58 :23Z 12.15 . 0005
```

- 'Current timestamp' represents the current running rmware timestamp. If 'N/A' is visible, then the timestamp entry is invalid (example: rst use of the feature or after resetting the timestamp).
- 'Next timestamp' represents the next rmware that is allowed to be burnt on the HCA. Updating the 'Next timestamp' requires an equal or newer timestamp to be provided.

## Resetting a Timestamp on Device

To reset the timestamp that was set on the device, run:

```
# flint -d /dev/mst/mt4115_pciconf0 timestamp reset
```

Resetting the timestamp on device causes invalidation of both 'Current timestamp' and 'Next timestamp' elds.

## Setting a Timestamp on Device

In case it is not possible to modify the rmware image, it is possible to set the timestamp directly on the device by specifying the timestamp and rmware version tied to it.

```
# flint -d /dev/mst/mt4115_pciconf0 timestamp set <UTC time> <Firmware version>
```

## Querying a Timestamp on Device

To view the timestamp that was set on the device, run:

```
# flint -d /dev/mst/mt4115_pciconf0 timestamp query Current timestamp : N/A. No valid timestamp found
```

```
Next timestamp : 2015 -12 -21T10: 58 :23Z 12.15 . 0005
```

- 'Current timestamp' represents the current running rmware timestamp. If N/A is visible, then the timestamp entry is invalid (example: rst use of the feature or after resetting the timestamp).
- 'Next timestamp' represents the next rmware that is allowed to be burnt on the HCA. Updating the 'Next timestamp' requires an equal or newer timestamp to be provided.

## Resetting a Timestamp on Device

To reset the timestamp that were set on the device, run:

```
# flint -d /dev/mst/mt4115_pciconf0 timestamp reset
```

Resetting the timestamp on device causes invalidation of both 'Current timestamp' and 'Next timestamp' elds.

## Important Notes

Please note the following:

- If a rmware image contains a timestamp, the burning tool will automatically attempt to set it on the device. If the operation succeeds, the rmware will be burnt.
- If a timestamp was only set on the device, the burning tool will prevent the burning of any rmware version dierent than the one set in the timestamp set operation.
- Lack of timestamp in both image and device will cause no checks to be performed.

## int/mlxburn Limitations

- When running int/mlxburn via an MTUSB-1 device, a burn/query command may take up to 45 minutes to complete.
- To accelerate the burn process add the ag -no\_ash\_verify to the command line which skips the ash verication step. This ag, however, does not verify if the image is burnt correctly.
- Burning an image to a ConnectX-3 adapter in Flash recovery mode may fail on some server types (that use PCIe spread spectrum). The tool may not be able to recognize the device's PCI CONF0 or the image burn may not complete successfully.
- To burn the device, use the MTUSB-1 connection.
- To load the newly burnt rmware image, a driver restart is required for ConnectX3/ConnectX-3 Pro cards.
- For fth generation (Group II) devices, run the mlxfwreset tool or reboot the system.

## Secure Host

Secure host is the general term for the capability of a device to protect itself and the subnet from malicious software through mechanisms such as blocking access of untrusted entities to the device conguration registers, directly (through pci\_cr or pci\_conf) and indirectly (through MADs).

<!-- image -->

## Warning

WARNING:

- Once a hardware access key is set, the hardware can be accessed only after the correct key is provided.
- If a key is lost, please refer to Key Loss Recovery.

## Note

- The hardware access in this mode is allowed only if a correct 64 bits key is provided.
- The secure host feature for ConnectX-3/ConnectX-3 Pro HCAs requires a MLNX\_OFED driver installed on the machine.

## Using Secure Host

Secure Host feature is supported for all NVIDIA® network adapters (listed in Group 1 and group 2). For group 1 network adapters, the user is required to generate and burn a rmware image that supports the feature (see 'Generating/Burning a Firmware Supporting Secure Host' below).

For Group 2 network adapters, the feature is supported on rmware version 1x.22.1002 or newer.

## Generating/Burning a Firmware Supporting Secure Host

1. Make sure you have INI and mlx les suitable for the device.
1. Add cr\_protection\_en=true under [HCA] section in the INI le.
2. Generate an image using mlxburn, for example run:
2. Burn the image on the device using int:
3. For changes to take eect, reboot is required.

```
-rel.mlx -conf ./secure_host.ini -
```

```
# mlxburn -fw ./fw4099 wrimage fw4099 .secure.bin
```

```
# flint -d /dev/mst/mt4099_pci_cr0 -i fw4099 .secure.bin b
```

## Setting the Secure Host Key

To set the key, run:

```
# flint -d /dev/mst/mt4099_pci_cr0 set_key Setting the HW Key - OK Restoring signature - OK
```

<!-- image -->

- Note

A driver restart is required to activate the new key.

## Disabling/Enabling Access to the Hardware

1. Access the hardware while hardware access is disabled:
2. Enable hardware access:

```
# flint -d /dev/mst/mt4099_pci_cr0 q on the device. E- Run "flint -d /dev/mst/mt4099_pci_cr0 hw_access enable"
```

```
E- Cannot open /dev/mst/mt4099_pci_cr0: HW access is disabled in order to enable HW access.
```

```
# flint -d /dev/mst/mt4099_pci_cr0 hw_access enable
```

```
22062011
```

```
Enter Key: ********
```

3. Disable hardware access:

```
# flint -d /dev/mst/mt4099_pci_cr0 hw_access disable
```

## Removing the Secure Host

## Note

This section is applicable to Group 1 network adapters only.

To remove the secure host feature:

1. Make sure you have INI and MLX le suitable for the device.
1. Remove cr\_protection\_en=true from the INI (if present)
2. Generate the image using mlxburn, for example run:
2. Burn the rmware on the device (make sure hardware access is enabled prior to burning):
3. Execute a driver restart in order to load the unsecure rmware:

```
-rel.mlx -conf ./unsecure_host.ini
```

```
# mlxburn -fw ./fw4099 -wrimage fw4099 .unsecure.bin
```

```
# flint -d /dev/mst/mt4099_pci_cr0 -i fw4099 .unsecure.bin b
```

# service openibd restart

## Key Loss Recovery

If a key is lost, there is no way to recover it using the tool. The only way to recover is to:

1. Connect the ash-not-present jumper on the card.
2. Reboot the machine.
3. Re-burn rmware(for Group 2 network adapters re-burn the rmware following the process in Burning a New Device.)
4. Remove the ash-not-present jumper.
5. Reboot the machine
6. Re-set the hardware access key

## Secure Firmware Update

<!-- image -->

## Note

Secure Firmware Update is supported only on ConnectX-4 onwards adapter cards.

A 'Secure rmware update' is the ability of a device to verify digital signatures of new rmware binaries, in order to assure that only ocially approved versions can be installed from the host, the network[1] or a Board Management Controller (BMC).

The rmware of devices with 'secure rmware up date' functionality (secure FW), restricts access to specic commands and registers that can be used to modify the rmware binary image on the ash, as well as commands that can jeopardize security in general. Most notably, the commands and registers for random ash access are disabled.

Secure FW veries new binaries before activating them, compared to legacy devices where this task is done by the update tool using direct ash access commands. In addition to signature verication, secure FW also checks that the binary is designated to the same device model, that the new rmware is also secured, and that the new FW version is not included in a forbidden versions blacklist. The rmware rejects binaries that do not match the verication criteria.

Secure FW utilizes the same 'fail safe' upgrade procedures, so events like power failure during update should not leave the device in an unstable state. The table below lists the impact of secure FW update on MFT tools.

| Tool           | Flow                                                     | Secure FW                                                    | With CS Token                                                | Blocked Commands    |
|----------------|----------------------------------------------------------|--------------------------------------------------------------|--------------------------------------------------------------|---------------------|
| int / mlxbur n | Burn FW                                                  | Working with controlled fw update                            | Working with controlled fw update                            |                     |
|                | Query                                                    | Working with controlled fw update                            | Working with controlled fw update                            |                     |
|                | Set GUIDs                                                | Working with controlled fw update                            | Working with controlled fw update                            |                     |
|                | Verify                                                   | Working partially (BOOT image)                               | Working partially (BOOT image)                               |                     |
|                | Set DV INFO: SET MFG, SET VSD, VPD                       | Not supported in Secure FW                                   | Not supported in Secure FW                                   | MFBA                |
|                | ROM OPS: BROM, DROM                                      | Not supported, BOOT image modication is not supported (MFBA) | Not supported, BOOT image modication is not supported (MFBA) | MFBA                |
|                | "-ocr" override cache replacement (Direct ash GW access) | Not supported in Secure FW                                   | Not supported in Secure FW                                   | Flash GW is blocked |
|                | HW SET (Set ash parameters)                              | Flash GW is blocked                                          | Flash GW is blocked                                          | Flash GW is blocked |

| Tool                   | Flow                         | Secure FW                          | With CS Token                     | Blocked Commands                                                                                                            |
|------------------------|------------------------------|------------------------------------|-----------------------------------|-----------------------------------------------------------------------------------------------------------------------------|
|                        | "--no_fw_ctrl" (Legacy Flow) | Not supported in Secure FW         | Not supported in Secure FW        | MFBA                                                                                                                        |
| mlxfw manag er / mlxup | Burn FW                      | Working with controlled fw update  | Working with controlled fw update |                                                                                                                             |
| mlxfw manag er         | with -- no_fw_ctrl           | Not supported in Secure FW         | Not supported in Secure FW        | MFBA                                                                                                                        |
| mlxdu mp               | fsdump                       | Blocked icmds                      | Working                           | gcif_get_ft_info, gcif_get_ft_list, gcif_get_fg, gcif_get_fg_list, gcif_get_fte, gcif_get_fte_list                          |
| mlxdu mp               | phyUc                        | Blocked icmds                      | working                           | gcif_phy_uc_get_array_ prop_px, gcif_phy_uc_set_get_d ata, gcif_phy_uc_get_array_ prop_EDR, gcif_phy_uc_get_array_ prop_HDR |
| mlxdu mp               | rxdump                       | CR-Space is locked & Blocked icmds | working                           | gcif_read_rx_slice_desc , gcif_read_rx_slice_pack et                                                                        |
| mlxdu mp               | sxdump                       | CR-Space is locked & Blocked icmds | working                           | gcif_read_wq_buf fer                                                                                                        |
| wqdu mp                | Dump QP contexts             | Blocked icmds                      | working                           | gcif_read_context                                                                                                           |
| wqdu mp                | Dump WQs                     | Blocked icmds                      | working                           | gcif_read_host_m em, gcif_read_q_en- try, gcif_qp_get_pi_ci                                                                 |
| wqdu mp                | ICM                          | Blocked icmds                      | working                           | gcif_read_icm                                                                                                               |

| Tool                 | Flow                            | Secure FW                                   | With CS Token                   | Blocked Commands                |
|----------------------|---------------------------------|---------------------------------------------|---------------------------------|---------------------------------|
|                      | WRITE QP (Devmon)               |                                             | working                         | gcif_write_context              |
| mget_ temp           | hw_access                       | Read Only CR- Space                         | working                         | Read Only CR- Space             |
| mcra                 | Read                            | working                                     | working                         | working                         |
| mcra                 | Write                           | Read Only CR- Space                         | working                         | Read Only CR- Space             |
| mstdu mp             | Read                            | working                                     | working                         | working                         |
| mlxtra ce / fwtrac e | MEM & FIFO                      | Only fwtrace is supported and only in Linux | working                         | Read Only CR- Space             |
| pckt_d rop           | uses write to CR- Space to work | Read Only CR- Space                         | working                         | Read Only CR- Space             |
| mlxlink              | working                         | working                                     | working                         | working                         |
| mlxreg               | working                         | working                                     | working                         | working                         |
| mlxca bles           | working                         | working                                     | working                         | working                         |
| mlxco ng             | working                         | working                                     | working                         | working                         |
| mlxfwr eset          | working                         | working                                     | working                         | working                         |
| i2c/ml xi2c          | Not relevant when not in livesh | Not relevant when not in livesh             | Not relevant when not in livesh | Not relevant when not in livesh |
| i2c/ml xi2c          | With Force ag (ENV VAR)         | Read Only CR- Space                         | working                         | Read Only CR- Space             |

## Secure Firmware Implications on Burning Tools

When Secure Firmware is enabled, the int output slightly changes due to the dierences in the underlying NIC accessing methods. Some functionalities may be restricted according to the device security level.

int query under secure mode:

```
# flint -d /dev/mst/mt4115_pciconf0 q Image type:      FS3 FW Version: 12.19 . 2278 FW Release Date: 7.6 . 2017 Description:     UID                GuidsNumber Base GUID:       7cfe90030029205e 4 Base MAC:        00007cfe9029205e 4 Image VSD: Device VSD: PSID:            MT_2190110032 Security Attributes: secure-fw, dev
```

<!-- image -->

## Note

Unavailable information is reported as N/A.

## Burning/Querying a Component

## Burning a Component Firmware Image

## Clock Synchronizer Images

The int utility enables the user to burn the Clock Synchronizer rmware from a binary image.

```
# flint --device <mst device> --image <clock synchronizer image> burn
```

Where:

| -d&#124;--device   | mst device                                 |
|--------------------|--------------------------------------------|
| -i&#124;--image    | Specied component rmwarew image le to use. |

## Querying the Component Firmware Image

## Clock Synchronizer Images

To query the Clock Synchronizer image on a device, use the following command line:

```
# flint --device <mst device> --component_type sync_clock
```

query\_components

To query the Clock Synchronizer image in a le, use the following command line:

# flint --image &lt;image file&gt; query

## mlxburn - Firmware Image Generator and Burner

mlxburn is a tool for rmware (FW) image generation and/or for burning a rmware image to the Flash/EEPROM attached to an NVIDIA device. Both functions or a single function of mlxburn can be activated by means of command line options (see mlxburn Synopsis). It can also query for rmware attributes (e.g., rmware version, GUIDs, etc.) and VPD info of adapter cards and switch systems.

mlxburn allows for customization of standard NVIDIA rmware for OEM specic needs (e.g., a specic adapter board type). See Customizing Firmware.

## Generating and Burning Firmware

The mlxburn rmware update ow is composed of two separate stages: image generation and image burning. In the image generation stage, a given NVIDIA rmware release in .mlx format is processed together with a board-specic conguration (.ini) le to generate a 'burnable' rmware image. This image is burnt to the Flash/EERPROM attached to an NVIDIA device in the second stage. The burning process retains device specic data such as GUIDs, UIDs, MACs, VSD, and BSN. Also, the burn process is failsafe by default.

FW Generation and Burning

<!-- image -->

mlxburn runs both stages by default, but it may perform only one by means of command options. If '-wrimage' is specied (see mlxburn Synopsis), only image generation is performed. Specifying the '-image' option skips the image generation stage and loads the provided image (generated in a previous run of mlxburn using the '-wrimage' option).

## Customizing Firmware

An NVIDIA rmware image can be customized (usually) to t a specic board type. The customization is done by using a FW parameter-set le in the image generation stage. This le has a .ini format. Each parameter-set le has a unique parameter-set ID (PSID), which is kept in the device Flash/EEPROM and allows retaining device conguration during future FW updates.

During a device FW update, mlxburn reads the PSID from the device and uses the corresponding .ini le when generating the FW image. mlxburn searches for the les in the same directory of the FW release. When mlxburn is used to generate an image le, or when no corresponding parameter-set le is found, the user should explicitly specify which parameter-set le to use.

To produce an image le the user needs to provide the option '-wrimage &lt;target le&gt;'. To actually burn the image to the Flash/EEPROM attached to an NVIDIA adapter or switch device, the user needs to specify the option '-dev &lt;mst device&gt;' (see the synopsis section below).

If run in burning mode, mlxburn auto-detects the rmware parameter-set with which the device was previously burnt. It locates and uses this parameter-set le to generate the appropriate image for the device (by merging the FW release with the specic parameterset required).

To inhibit image generation, the '-image &lt;pre-generated-image-le&gt;' should be used. It instructs mlxburn to use the given le for burning the device.

## mlxburn Synopsis

```
#mlxburn [-h][-v] <-dev mst-device|-wrimage fw-image> <-fw mellanox-fw-file|-image fw-image|-img_dir img_direcory|-fw_dir fw_dir> [-conf fw-conf-file][-nofs][-nofs_img][-striped_image][-format BINARY|IMAGE] [-dev_type device type] [-exp_rom <exp_rom_file>][-exp_rom_dir <exp_rom_dir>] [-force][-conf_dir <conf_dir>] [-gb_bin_file <gb_bin_file>] [-fwver][-vpd][-vpd_rw][-vpd_prog_rw <rw-keywordsfile>] [-vpd_set_keyword <keyword-assignment>] [-set_pxe_en <(port1|port2)=(enable|disable)>] [-prof_file <profiles file>] [query] [-conf_dir_list <dir1,dir2,...,dirn>] [-noencrypt]
```

Note: The '-fwver' ag is not supported in Connect-IB, Switch-IB, ConnectX-4, and ConnectX-5 devices.

where:

| -dev_type <mellanox- device-number>   | mlxburn must know the device type in order to work properly. Use this ag if device type auto-detection fails. Example: -dev_type 23108 Supported NVIDIA device types: HCAs/NICs: 25408, 25418, 26418, 26428, 25448, 26448, 26468, 26478, 25458, 26458, 26438, 26488, 4099, 4103,   |
|---------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

|                                     | 4113, 4115, 4117, 4119, 4121, 41680, 41681, 41682. Switches: 48436, 48437, 48438, 51000, 52000, 52100, 53000, 53100.                                                                                                                                                                                                                                                                                                                                                                                         |
|-------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| -fw <mellanox-fw-le>                | Specify NVIDIA FW released Firmware File to use (le extension is .mlx)                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| -conf <parameter-set- le>           | FW conguration le (.ini). Needed when generating image (not using -dev ag) or if conguration auto detection fails.                                                                                                                                                                                                                                                                                                                                                                                           |
| -conf_dir <dir>                     | When specied, the auto detected conguration les will be looked for in the given directory, instead of in the rmware le directory. Applicable for burn operation.                                                                                                                                                                                                                                                                                                                                             |
| -gb_bin_le <gb_bin_le>              | Integrate the given gearbox binary le to the FW image.                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| -dev <mst-dev>                      | Burn the image using the given mst device                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| -exp_rom <exp-rom- le>              | Integrate the given expansion rom le to the FW image. The given le may be in .img or bin/.rom (raw binary) format. If the exp-rom-le is set to "AUTO", expansion rom le is auto detected from the les rom in the exp_rom_dir (see below). NOTE: Exp rom auto detection is done for devices that are already burned with an exp-rom image. If "-exp_rom AUTO" is specied for a device with no exp- rom, it would be burnt with no exp rom. To add exp-rom to a device, manually supply the exp rom le to use. |
| -exp_rom_dir <exp_rom_dir>          | The directory in which to look for expansion rom le when "- exp_rom AUTO" is specied. By default, exp-rom les are searched in <fw le directory>/exp_rom/*                                                                                                                                                                                                                                                                                                                                                    |
| -force                              | None interactive mode. Assume "yes" for all user questions.                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| -format <BINARY&#124;IMAGE>         | Specify which image format to use. Can be specied only with the -wrimage ag. Default is BINARY.                                                                                                                                                                                                                                                                                                                                                                                                              |
| -fw_dir <dir>                       | When specied, the auto detected fw les will be looked for in the given directory. Applicable for burn operation.                                                                                                                                                                                                                                                                                                                                                                                             |
| -conf_dir_list <dir1,dir2,...,dirn> | When specied, the auto detected conguration les will be looked for in the given directories, instead of in the rmware le directory. Applicable for burn operation.                                                                                                                                                                                                                                                                                                                                           |

| -fwver                               | When a device is given: Display current loaded rmware version. When a FW le is given (-fw ag): Display the le FW version. Note: The '-fwver' ag is not supported in Connect-IB devices.                                                                                                                                                                                                                                                                                                                                                        |
|--------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| -h                                   | Display a short help text                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| -image <fw-image-le>                 | Do not generate image. Use the given fw image instead                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| -img_dir <image directory>           | Do not generate image. Select the image to burn from the *.bin in the given directory                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| -nofs                                | When specied, burn process will not be failsafe.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| -nofs_img                            | When specied, generated image will not be failsafe, and burn process will not be failsafe                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| -striped_image                       | When specied, generated image will be in striped format, and will indicate that the image is in striped format when queried.                                                                                                                                                                                                                                                                                                                                                                                                                   |
| -query                               | Query the HCA/Switch device for rmware details, e.g. Firmware Version, GUIDs, etc. In addition to the above ags, Mlxburn can also accept the following ags/options, which are passed to the underlying burning tool: -banks -use_image_ps -skip_is -mac(s) -guid(s) -sysguid -vsd -ndesc -bsn -pe_i2c -se_i2c -is3_i2c -no -uid(s) -log -blank_guids -ash_params -allow_psid_change -no_ash_verify -use_image_rom -override_cache_replacement -use_image_guids See the int tool documentation for HCA/4th gen switches/Bridge burning options. |
| -v                                   | Print version info and exit                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| -V <INFORM&#124;WARNING&#124;DE BUG> | Set verbosity level. Default is WARNING                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| -vpd 1,2                             | Display the read only section of the PCI VPD (Vital Product Data) of the given device                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| -vpd_rw 1,2                          | (on Linux only) : Display also the read/write section of the PCI VPD of the given device.                                                                                                                                                                                                                                                                                                                                                                                                                                                      |

| -wrimage <fw-image- le>       | Write the image to the given le.   |
|-------------------------------|------------------------------------|
| -s, --i2c-secondary <address> | Change the I2C secondary address.  |

Note 1. The VPD query may not be enabled on certain board types. Also, VPD operations are available only for devices with a PCI interface.

Note 2. Running multiple VPD access commands in parallel on the same device, by mlxburn or any other VPD access tool, may cause the commands to fail. VPD access commands should be run one at a time.

## Connect-IB, Switch-IB, Switch-IB 2, NVIDIA Spectrum, ConnectX-4, and ConnectX-4 Lx Initial Burning Options

The following options are relevant when generating an image for initial burning. The image contains the VPD and the GUIDs that are in a read-only area on ash.

```
[ -vpd_r_file <vpd_r_file>] [ -base_guid <GUID>]
```

## where:

| -vpd_r_le <vpd_r_le>   | Embed the given VPD Read-Only section in the generated image. The vpd_r_le should contain the vpd read only section and the rst dword of the vpd writeable section. The le is in binary format, and its size must be a multiple of 4 bytes. Please refer to PCI base spec for VPD structure info.                          |
|------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| -base_guid <GUID>      | Set the given GUID as the image base GUID. The base GUID is used to derive GUIDs and MACs for the HCA ports. It is assumed that 16 GUIDs (base_guid to base_guid + 15) are reserved for the card. Note: On ConnectX-4/ConnectX-4 Lx/ConnectX-5/ConnectX-5 Ex, only GUIDs will be derived according to the HCA conguration. |
| -base_mac <MAC>        | Set the given MAC as the image base MAC. The base MAC is used to derive MACs for the HCA ports according to the device conguration (ConnectX-4/ConnectX-4 Lx/ConnectX-5/ConnectX-5 Ex).                                                                                                                                    |
| -vsd <string>          | Write this string, of up to 208 characters, to VSD section.                                                                                                                                                                                                                                                                |

## Additional mlxburn Options

The following is a list of additional options. Please see .mlxfwmanager - Firmware Update and Query Tool v4.18.1 for the HCA options.

```
-banks  -use_image_ps  -skip_is  -mac(s)  -guid(s) -sysguid  ndesc  -bsn  -use_image_guids  -pe_i2c  -se_i2c  -is3_i2c  -no  qq  -uid(s)  -log  -blank_guids  -flash_params  -allow_psid_change  -no_flash_verify  -use_image_rom
```

```
-override_cache_replacement  -ocr  -ignore_dev_data  -use_dev_rom -no_fw_ctrl
```

<!-- image -->

## Note

The arguments of the -guids and -macs ags must be provided within quotation marks; for example, mlxburn -macs '0002c900001 0002c900002'.

## Examples of mlxburn Usage

## Host Channel Adapter Examples

To update rmware on an MT25408 ConnectX adapter device with the conguration le (.ini) auto-detected, enter:

```
# mlxburn -fw ./fw-ConnectX3-rel.mlx -dev /dev/mst/mt4099_pci_cr0
```

To generate a failsafe image le for the same adapter above without burning, enter:

```
# mlxburn -fw ./fw-ConnectX3-rel.mlx -conf ./MCX354A-FCB_A2-
```

```
A5.ini -wrimage ./fw4099 .bin
```

To update rmware on the same adapter above with the conguration le (.ini) explicitly specied, enter:

```
# mlxburn -fw ./fw-ConnectX3-rel.mlx -dev /dev/mst/mt4099_pci_cr0 -conf ./CX354A-FCB_A2- A5.ini
```

## ConnectX-5 Examples

To generate a failsafe image le for ConnectX-5 device without burning, enter:

# mlxburn -fw FW/fw-ConnectX-5.mlx -conf FW/CX515A-CCA\_Ax.ini -wrimage fwConnectX-5-CX515A- CCA\_Ax.bin -base\_guid 0x002c90330123e00

To update rmware on a ConnectX-5 device, enter:

```
# mlxburn -i fw-ConnectX5 /dev/mst/mt4115_pciconf0
```

## ConnectX-4 Examples

To generate a failsafe image le for ConnectX-4 device without burning, enter:

```
.mlx -conf FW/MCX456A-ECA_Ax.ini -
```

```
# mlxburn -fw FW/fw-ConnectX4 wrimage fw-ConnectX4 -MCX- 456A-ECA_Ax.bin -base_guid
```

```
-CX515A-CCA_Ax.bin -d
```

To update rmware on a ConnectX-4 device, enter:

```
# mlxburn -i fw-ConnectX4 /dev/mst/mt4113_pciconf0
```

```
-MCX456A-ECA_Ax.bin -d
```

## ConnectX-4 Lx Examples

To generate a failsafe image le for ConnectX-4 Lx device without burning, enter:

```
# mlxburn -fw FW/fw-ConnectX4Lx.mlx -conf FW/MCX4131A-GCA_Ax.ini -wrimage fw-ConnectX-4LX- MCX4131A-GCA_Ax.bim -base_guid 0xe41d2d0300ab2a4e -base_mac 0000e41d2dab2a4e
```

To update rmware on a ConnectX-4 Lx device, enter:

```
# mlxburn -i fw-ConnectX-4LX-MCX4131A-GCA_Ax.bim -d /dev/mst/mt4117_pciconf0
```

## Connect-IB Examples

To generate a failsafe image le for Connect-IB device without burning, enter:

```
# mlxburn -fw FW/fw-ConnectIB.mlx -c FW/MCB194A-FCA_A1.ini -wrimage fwConnectIB-MCB194A- FCA_A1.bin -base_guid 0x0002c903002ef500
```

To update rmware on a Connect-IB device, enter:

```
# mlxburn -i fw-ConnectIB-MCB194A-FCA_A1.bin -d
```

```
/dev/mst/mt4113_pciconf0
```

## SwitchX Switch Examples

Burn an MT51000 switch system using the In-Band access method:

```
# mlxburn -dev /dev/mst/SW_MT51000_000002c900002100_lid-0x000E -fw ./fw-sx.mlx
```

Generate an MT51000 image and perform an In-Band update of the device with LID 0xE:

```
# mlxburn -dev lid0x000E -fw ./fw-sx.mlx
```

Generate and burn a new MT51000 via I2C:

Set the I2C network to access the SwitchX switch.

```
# mlxi2c -d /dev/mst/mtusb1 p SX
```

Burn the new image (the ash is still blank) specifying the Node GUID, system GUID, base MAC and Switch MAC. Note that 4 guids (in quotes) should be specied as an argument to the -guids ag. The 2 middle GUIDs are ignored by SwitchX and should be set to 0.

```
# mlxburn -d /dev/mst/mtusb1 -fw ./fw-sx.mlx -conf MSX6025F_A1.ini -guids "000002c900002100 0 0 000002c900002100" -macs "0002c9002100 0002c9002101" -nofs
```

## NVIDIA Spectrum Examples

To generate a failsafe image le for a NVIDIA Spectrum device without burning, enter:

mlxburn -fw FW/fw-SwitchEN.mlx -c FW/MSN2700-Cxxx\_Ax.ini -wrimage fw-SpectrumMSN2700-Cxxx-\_Ax.bin -base\_guid e41d2d030045a240 -base\_mac 0000e41d2d45a240

To update rmware on a Spectrum device, enter:

```
mlxburn -i fw-Spectrum-MSN2700-Cxxx_Ax.bin -d /dev/mst/mt52100_pciconf0
```

## Switch-IB Examples

To generate a failsafe image le for a Switch-IB device without burning, enter:

```
mlxburn -fw FW/fw-SwitchIB.mlx -c FW/MSB7700-E_Ax.ini -wrimage
```

fw-SwitchIB-MSB7700-E\_Ax.bin - base\_guid 0x0002c903002ef500

To update rmware on a Switch-IB device, enter:

```
mlxburn -i fw-SwitchIB-MSB7700-E_Ax.bin -d /dev/mst/SW_MT52000_000011111101a24c_lid-0x0006 ,mlx4_0, 1
```

Switch-IB 2 Examples

To generate a failsafe image le for a Switch-IB 2 device without burning, enter:

```
mlxburn -fw FW/fw-SwitchIB2 .mlx -c FW/MSB7800-Exxx_Ax.ini wrimage fw-SwitchIB2 - MSB7800- Exxx_Ax.bin -base_guid
```

## 7cfe900300a5a620

To update rmware on a Switch-IB 2 device, enter:

```
- MSB7800-Exxx_Ax.bin -d
```

```
mlxburn -i fw-SwitchIB2 /dev/mst/mt53000_pciconf0
```

## Exit Return Values

The following exit values are returned:

- 0 - successful completion
- &gt;0 - an error occurred

## mlxfwreset - Loading Firmware on 5th Generation Devices Tool

The mlxfwreset tool enables the user to load updated rmware on a NIC/switch without having to reboot the machine. The mlxfwreset tool supports 5 th  Generation (Group II) HCAs and allows a smooth rmware upgrade.

<!-- image -->

## Note

This feature is supported if either reset type 3 (ARM RESET), which is the default starting from this version, or 4 (ARM SHUT DOWN), and reset level 1 (IMMEDIATE RESET) are supported.

## Tool Requirements

- Access to device through PCI conguration cycles
- Supported OSs: FreeBSD, Linux, Windows

## Query Command

```
mlxfwreset -d <device> query
```

## Reset Command

```
mlxfwreset -d <device> reset-[y] [--level < 0 , 3 , 4 >] [--type < 0 .. 2 >] [--sync < 0 , 1 >] [-s] [-m]
```

## mlxfwreset Synopsis

Where:

| q&#124;query              | Query supported reset level/type/sync.         | N/A for switch devices.   |
|---------------------------|------------------------------------------------|---------------------------|
| r&#124;reset              | Execute reset.                                 | -                         |
| reset_fsm_register        | Reset the multi-host synchronization register. | -                         |
| -d&#124;--device <device> | Device to work with.                           | -                         |
| -l&#124;--level <0,1,3,4> | Run reset with the specied reset-level.        | N/A for switch devices.   |
| -t&#124;--type <0..4>     | Run reset with the specied reset-type.         | N/A for switch devices.   |
| --sync <0,1>              | Run reset with the specied reset-sync.         | N/A for switch devices.   |
| -y&#124;--yes             | Answer 'yes' on prompt.                        | -                         |

| -m&#124;--mst_ags MST_FLAGS   | Provide mst ags to be used when invoking mst restart step. For example: --mst_ags="- with_fpga".   | This option is support ed in Linux OSes only. N/A for switch devices.   |
|-------------------------------|----------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------|
| -s&#124;--skip_driver         | Skip driver start/stop stage (driver must be stopped manually).                                    | N/A for switch devices.                                                 |
| -v&#124;--version             | Print tool version.                                                                                | -                                                                       |
| -h&#124;--help                | Show help message and exit.                                                                        | -                                                                       |

## Reset Levels and Types

Reset levels and types depend on the extent of the changes introduced when updating the device's rmware. The tool will display the supported reset levels and types that will ensure the loading of the new rmware. Those reset levels and types are:

- Reset-levels:
- 0: Driver, PCI link, network link will remain up ("live-Patch")
- 1: Only ARM side will not remain up ("Immediate reset")
- 3: Driver restart and PCI reset
- 4: Warm Reboot
- Reset-types (relevant only for reset-levels 1, 3, 4):
- 0: Full chip reset
- 1: Phy-less reset ("port-alive" - network link will remain up) - Not Suppported
- 2: NIC only reset (for SoC devices)
- 3: ARM only reset

<!-- image -->

## Note

The exact reset-level and reset-types needed to load new the rmware may dier as they depend on the dierence between the running rmware and the rmware we are upgrading to.

## Reset Sync

- Reset-sync indicates who is responsible for the synchronization mechanism between the hosts on the Multi-Host setup (relevant only for reset-level 3):
- 0: Tool is the owner
- 1: Driver is the owner

## mlxfwreset for Switch Devices

Running mlxfwreset on a switch device is done in the same form as running mlxfwreset on a NIC. The only dierence is that there are no level, types or sync parameters.

## mlxfwreset for Multi-Host NICs

Running mlxfwreset on a Multi-Host setup enables you to choose one of the supported reset-sync. To check which reset-sync are supported on your device, run the query command prior to the reset command.

- When running reset with reset-sync "0" ("tool is the owner"), the tool must be ran simultaneously on all the hosts. Note that a time-out of 3 minutes is expected for all the hosts until they join the reset process.
- When running reset with reset-sync "1" ("driver is the owner"), the tool must be ran on a single host.
- Note

<!-- image -->

reset-sync "1" ("driver is the owner") is supported only when the rmware and all the drivers on all the hosts support it.

## mlxfwreset for SmartNICs

Running mlxfwreset on a SmartNIC device is identical to running mlxfwreset on a MultiHost setup while the integrated Arm is considered as one of the hosts.

The procedure on a SmartNIC device is to run mlxfwreset rst from the integrated Arm and then from all other hosts.

<!-- image -->

## Note

Depending on the reset-type, the integrated Arm might get reset. In case Arm is reset, the mlxfwreset on the host will wait for the Arm to complete the reboot process.

## mlxfwreset after Changing Congurations using mlxcong

Some conguration changes require PCI rescan by the user, in this case, mlxfwreset will print the following warning message:

```
"-W- PCI rescan is required after device reset."
```

## Examples of mlxfwreset Usage

To query the default and supported options to reset a device, run:

```
# mlxfwreset -d /dev/mst/mt4113_pciconf0 query
```

Example:

```
Reset-levels: 0 : Driver, PCI link, network link will remain up ( "live-Patch" )  -Not Supported 1 : Only ARM side will not remain up ( "Immediate reset" ).         -Not Supported 3 : Driver restart and PCI reset -Supported     ( default ) 4 : Warm Reboot -Supported Reset-types (relevant only for reset-levels 1 , 3 , 4 ): 0 : Full chip reset -Supported     ( default ) 1 : Phy-less reset ( "port-alive" - network link will remain up)   -Not Supported 2 : NIC only reset ( for SoC devices)                              Not Supported 3 : ARM only reset -Not Supported 4 : ARM OS shut down -Not Supported Reset-sync (relevant only for reset-level 3 ): 0 : Tool is the owner -Supported     ( default ) 1 : Driver is the owner -Supported In the new mlxfwreset for BF2 and BF3, sync1 is the default . Sync0 is not supported.
```

To reset the device in order to load the new rmware, run:

Or:

mlxfwreset -d /dev/mst/mt53100\_pciconf0 reset -y

## Example

3 : Driver restart and PCI reset Continue with reset?[y/N] y -I- Stopping Driver              -Done -I- Sending Reset Command To Fw  -Done -I- Resetting PCI                -Done -I- Starting Driver              -Done -I- Restarting MST               -Done -I- FW was loaded successfully.

To reset a device with a specic reset level to load new rmware, run:

# mlxfwreset -d /dev/mst/mt4113\_pciconf0 -l 4

## Example

Requested reset level for device, /dev/mst/mt4113\_pciconf0: 4 : Warm Reboot Continue with reset?[y/N] y -I- Sending reboot command to machine

```
reset
```

## # mlxfwreset -d /dev/mst/mt4113\_pciconf0 reset

## mlxfwreset Limitations

The following are the limitations of mlxfwreset:

- Executing a reset-level or reset-type or reset-sync that is not supported (as shown in the query command) will yield an error
- When burning rmware with int/mlxburn at the end of the burn the following message is displayed:
- -I- To load new FW run mlxfwreset or reboot machine.

If this message is not displayed, a reboot is required to load a new rmware.

- On an old rmware, after a successful reset execution, attempting to query or reset again will yield an error as the load new rmware command was already sent to the rmware.
- In case mlxfwreset exits with error after the 'Stopping driver' step and before the 'Starting driver' step, the driver will remain down. The user should start the driver manually in this case.
- mlxfwreset for switch devices does not work over InniBand or remote connection.

## mlxphyburn - Burning Tool for Externally Managed PHY

Mlxphyburn tool allows the user to burn rmware of an externally managed PHY. The tool burns and veries a pre-compiled binary PHY rmware image on the PHY's ash. It is supported only on Linux.

## Tool Requirements

- ConnectX-3/ConnectX-3 Pro with an externally managed PHY
- A device that has access to the PHY ash module
- MLNX\_OFED driver (if installed) must be down
- Access to the device through the PCI interface (pciconf/pci\_cr)

- Firmware version that supports access to an externally managed PHY
- Version 2\_33\_5000 and above

## mlxphyburn Synopsis

```
# mlxphyburn [-d <device>] [-i Phy_fw_image] b[urn]|q[uery]
```

## where:

| -d&#124;--dev <device>       | Device which has access to the PHY.       |
|------------------------------|-------------------------------------------|
| -i&#124;--img <PHY_fw_image> | PHY rmware image.                         |
| -v&#124;--version            | Display version info.                     |
| -h&#124;--help               | Display help message.                     |
| b[urn]                       | Burn given PHY image on the device's PHY. |
| q[uery]                      | Query PHY FW on device.                   |

<!-- image -->

## Note

If no device is specied, mlxphyburn will attempt to burn the PHY rmware image on all mst devices on the machine.

## Examples of mlxphyburn Usage

Burn Example

```
# mlxphyburn -d /dev/mst/mt4099_pciconf0 -i Firmware_1. 37 .10_N32722.cld burn -I- attempting to burn PHY Fw on device: /dev/mst/mt4099_pciconf0 -I- Burning...(Process might take a few minutes)
```

- -I- Device burned and verified.

## Query Example

```
# mlxphyburn -d /dev/mst/mt4099_pciconf0 q -I- Querying device: /dev/mst/mt4099_pciconf0 Flash Type   : Atmel AT25DF041A FW version   : 1.37 Image ID     : 1.37 . 10 InterfaceMasters N32722 Apr 14 , 2014 12 : 21 : 00 Image ROM ID : 0
```

## mlx\_fpga - Burning and Debugging Tool for NVIDIA Devices with FPGA

<!-- image -->

## Note

The mlx\_fpga utility will be deprecated as of MFT v4.18.0.

mlx\_fpga tool allows the user to burn and update a new FPGA image on NVIDIA Innova ™ adapter cards. For instructions on how to burn, please refer to Burning the FPGA's Flash Device using the mlx\_fpga Burning Tool.

The tool also enables the user to read/write individual registers in the FPGA conguration space.

## Tool Requirements

- An Innova IPsec 4 Lx EN / Innova Flex 4 Lx EN adapter card with an FPGA device
- For Innova IPsec 4 Lx EN: Load the mlx5\_fpga\_tools module

- For Innova Flex 4 Lx EN: Load the mlx\_accel\_tools module

Note: The module is included in the Innova driver which is supplied for this product line only, and available through the Support.

- Start mst service with the fpga lookup ag (mst start --with\_fpga)

## mlx\_fpga Synopsis

where:

| -d&#124;--device <device>         | FPGA mst device interface                                     |
|-----------------------------------|---------------------------------------------------------------|
| -v&#124;--version                 | Display version info                                          |
| -h&#124;--help                    | Display help message                                          |
| -f&#124;--force                   | Non-interactive mode, answer yes to all questions             |
| r &#124;read <addr>               | Read debug register in address                                |
| w &#124;write <addr> <data>       | Write data to debug register in address                       |
| b &#124;burn <image le/s>         | Burn the image on the ash                                     |
| l &#124;load                      | Load image from ash (--factory - load image from factory ash) |
| clear_semaphore                   | Unlock ash controller semaphore                               |
| reset                             | Reset ash controller (--gw) or FPGA (--fpga)                  |
| q &#124;query                     | Query general FPGA information                                |
| set_fw_mgmt <disable&#124;enable> | Disable/Enable FPGA management by the Firmware                |

## Examples of mlx\_fpga Usage

## Adding FPGA mst Device Interface

For Innova IPsec 4 Lx EN: Load the mlx5\_fpga\_tools module.

```
# modprobe mlx5_fpga_tools
```

```
# mst start --with_fpga
```

```
# mst status MST modules: ------------MST PCI module is not loaded MST PCI configuration module is not loaded MST devices: ------------No MST devices were found nor MST modules were loaded. You may need to run 'mst start' to load MST modules. FPGA devices: -------------------/dev/mst/mt4117_pciconf0_fpga_i2c /dev/mst/mt4117_pciconf1_fpga_rdma1
```

Note: In the last line, it is recommended to use the RDMA device as it is faster. I2C is used for recovery purposes when RDMA is not functional.

For Innova Flex 4 Lx EN: Load the mlx\_accel\_tools module.

```
# modprobe mlx_accel_tools # mst start --with_fpga # mst status MST modules: ------------MST PCI module is not loaded MST PCI configuration module is not loaded MST devices: ------------No MST devices were found nor MST modules were loaded. You may need to run 'mst start' to load MST modules. FPGA devices: -------------------/dev/mst/mt4117_pciconf0_fpga_i2c /dev/mst/mt4117_pciconf1_fpga_rdma
```

Note: In the last line, it is recommended to use the RDMA device as it is faster. I2C is used for recovery purposes when RDMA is not functional.

For recovery only, where modules are broken or missing.

```
# mst start --with_fpga_fw_access Starting MST (Mellanox Software Tools) driver set Loading MST PCI module - Success Loading MST PCI configuration module - Success Create devices Unloading MST PCI module (unused) - Success # mst status MST modules: ------------MST PCI module is not loaded MST PCI configuration module loaded MST devices: ------------/dev/mst/mt4117_pciconf0         - PCI configuration cycles access. domain:bus:dev.fn= 0000 : 01 : 00.0 addr.reg= 88 data.reg= 92 Chip revision is: 00 FPGA devices: -------------------/dev/mst/mt4117_pciconf0_fpga
```

<!-- image -->

## Note

The mlx5\_fpga\_tools and the mlx\_accel\_tools modules must be down before trying to recover the FPGA mst Device Interface.

## Burning the FPGA's Flash Device using the mlx\_fpga Burning Tool

mlx\_fpga tool burns a .bin le onto the FPGA ash device.

The Innova Flex .bin le must be generated according to the instructions listed in the Innova Flex Adapter Card User Manual.

<!-- image -->

## Note

It is recommended to burn the FPGA device using an RDMA device as it faster and it shortens the burning time.

1. Burn the image.
2. Load the FPGA image from ash according to 'Loading the Tool' below or power cycle the machine for change to take eect.

```
# mlx_fpga -d <device> burn image.bin
```

## Loading the Tool

Load an FPGA image from user congurable ash:

```
# mlx_fpga -d <device> l/load <optional: load options>
```

where &lt;optional: load options&gt; is:

| --factory   | Load FPGA image from factory ash               |
|-------------|------------------------------------------------|
| --user      | Load FPGA image from user ash [Default option] |

## Debugging the Tool

Reading One Debug Register:

# mlx\_fpga -d &lt;device&gt; read 0x0

Writing One Debug Register:

# mlx\_fpga -d &lt;device&gt; write 0x0 0x0

## Updating the FPGA Image

In order to verify the new image burned to the FPGA, the user can use mlx\_fpga tool and read the following registers:

| Name           | Addre ss   | Rang e    | Defa ult   | RW   | Description                                                                                                                                                                                                         |
|----------------|------------|-----------|------------|------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| image_v ersion | 0x900 000  | 31:00 :00 | 0x0        | RO   | Version of the image increased on every synthesis.                                                                                                                                                                  |
| image_d ate    | 0x900 004  | 31:00 :00 | 0x0        | RO   | Image date of creation. The hex number is actually the decimal value, i.e. 0x12011995 means 12/01/ 1995 in DD/MM/YY: bits [31:24] = day of creation bits [23:16] = month of creation bits [15:0] = year of creation |
| image_ti me    | 0x900 008  | 31:00 :00 | 0x0        | RO   | Image time of creation. The hex number is actually the decimal value, i.e. 0x00015324 means 01:53:24 in HH:MM:SS: bits [23:16] = hour (00..23)                                                                      |

| Name   | Addre ss   | Rang e   | Defa ult   | RW   | Description                                                  |
|--------|------------|----------|------------|------|--------------------------------------------------------------|
|        |            |          |            |      | bits [15:8] = minutes (00..59) bits [7:0] = seconds (00..59) |

<!-- image -->

## Note

Innova Flex users should refer to the Innova User Manual for more information.

## cpldupdate - Tool for Programming On-Board CPLDs on NVIDIA Devices

cpldupdate tool allows the user to program on-board CPLDs on supporting NVIDIA products. The on-board CPLDs, as well as the core engine for programing them, are provided by Lattice Semiconductors.

cpldupdate accepts VME les as input and programs the appropriate CPLD on the device. The CPLD ID is embedded in the VME le. The user need not be aware of the board composition.

A VME le is the data le for use with the ispVM Embedded programming software. The le is essentially a binary version of an SVF le. SVF commands and data are stored in a binary format (with optional compression) for ecient storage and processing by embedded microprocessors. The ispVM Embedded software, provided as source code in C, interprets the VME data to manipulate the JTAG signals of connected target devices.

cpldupdate tool was provided by Lattice Semiconductors and was modied to t NVIDIA needs.

For NVIDIA Quantum and Spectrum-2 switches, the CPLD update can be performed via GPIO instead using the rmware interface. By default, cpldupdate will use GPIO for Quantum and Spectrum-2 switches (if "--dev" option is specied), However, the user

```
can use the "--fw" option to run cpldupdate via the rmware. Alternatively, the user can dismiss the "--dev" ag and use the "--gpio" .
```

For NVIDIA Spectrum-1 switches ( SN2201) , the CPLD update must be performed via GPIO. The user must use the "--uncustomized" option in addition to the "--gpio" option in this case.

## Tool Requirements

- CPLD bearing board

## cpldupdate Synopsis

```
# cpldupdate [option] vme_file [vme_file]
```

## where:

| --dev <device>         | <device> (e.g. lid-N, /dev/mst/mt4115_pciconf0).                                                 |
|------------------------|--------------------------------------------------------------------------------------------------|
| --gpio                 | Update CPLD using GPIO.                                                                          |
| --fw                   | Update CPLD using FW.                                                                            |
| --idcode <num_of_bits> | Run IDCODE command and exits.                                                                    |
| --print-progress       | Print progress indication.                                                                       |
| --uncustomized         | Update CPLD via GPIO on NVIDIA Spectrum-1 ( SN2201) switches.                                    |
| --cpld_chain           | Provides an option to select which chain to burn, possible chains are CPLD, FPGA and full chain. |

## Burn Example

```
# cpldupdate --dev /dev/mst/mt52000_pciconf0
```

```
./cpld000039_v0100.vme Lattice Semiconductor Corp. ispVME(tm) V12. 2 Copyright 1998 -2012 .
```

```
Customized for Mellanox products. Processing virtual machine file (./cpld000039_v0100.vme)...... +=======+ | PASS! | +=======+
```

## mstcongestion - Tool for Setting Congestion Mode and Action

mstcongestion is a tool used to congure device's behavior in case of excessive ingress trac where the ingress trac is higher than the PCIe capability. The excessive trac can either be dropped (drop action) or marked as CE (Congestion Encountered) in the IP header.

The tool can work in either aggressive mode where trac is dropped/marked in an aggressive way, or in dynamic mode where the drop/mark in more relaxed.

- Note

mstcongestion is not supported in ESXi 7.0.

- Note

mstcongestion is supported on ConnectX-4 Lx onwards Multi-Host devices only.

## Tool Requirements

- Firmware version ConnectX-4 Lx: 14.23.1020 or later

## mstcongestion Synopsis

# mstcongestion [option] [-d|--device &lt;PCI DEVICE&gt;] [--mode &lt;MODE&gt;] [--action &lt;ACTION&gt;] [-q|--query] [-h|--help] [-v|--version]

## where:

| -d&#124;--device <PCI DEVICE>   | NVIDIA PCI device address                                                                                                                     |
|---------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|
| --mode <MODE>                   | Set Mode, options are: [aggressive &#124; dynamic]                                                                                            |
| --action <ACTION>               | Set Action, options are: [disabled &#124; drop &#124; mark] Note: The 'mark' option is available only if the driver supports such capability. |
| -q&#124;--query                 | Query congestion                                                                                                                              |
| -h&#124;--help                  | Show help message and exit                                                                                                                    |
| -v&#124;--version               | Show version and exit                                                                                                                         |

## mlxprivhost - NIC Conguration by the Host Restriction Tool (Zero Trust Mode)

mlxprivhost enables the user to restrict the hosts from managing the device in case the BlueField DPU is in a Zero Trust environment, and the host cannot be considered 'trusted'.

<!-- image -->

<!-- image -->

- Note

mlxprivhost is supported in Linux only.

- Note

<!-- image -->

mlxprivhost is not supported in ESXi 7.0.

## Note

This utility is supported in BlueField devices only.

## mlxprivhost Synopsis

mlxprivhost [OPTIONS] &lt;command&gt; [parameters…]

- Restrict conguration takes eect immediately, but disabling/enabling RShim requires power cycle
- A zero-trust (restricted) host will not be able to perform operations that can compromise the DPU, such as:
- Port ownership - the host cannot assign itself as port owner
- Hardware counters - the host does not have access to hardware counters
- Tracer functionality is blocked
- RShim interface is blocked
- FW ash is restricted
- For Multi-host systems, the tool is compatible with rmware versions starting from xx.31.10xx and later

## where:

| -h, --help    | Shows this help message and exit        |
|---------------|-----------------------------------------|
| -v, --version | Shows program's version number and exit |

| -d <dev>, -- device <dev>   | Device to work with.                                                                                                                |
|-----------------------------|-------------------------------------------------------------------------------------------------------------------------------------|
| -- disable_rshim            | When TRUE, the host does not have an RSHIM function to access the embedded CPU registers (power cycle is required to apply changes) |
| -- disable_trace r          | When TRUE, the host will not be allowed to own the Tracer (requires FW reset to be applied)                                         |
| -- disable_coun ter_rd      | When TRUE, the host will not be allowed to read Physical port counters (requires FW reset to be applied)                            |
| -- disable_port_ owner      | When TRUE, the host will not be allowed to be Port Owner (requires FW reset to be applied)                                          |
| r,restrict                  | Set all external hosts as zero-trust (restricted) except of the one that called the command                                         |
| p,privilege                 | Set all external hosts privileged except the one that called the command                                                            |
| q,query                     | From external HOST: query the status of the host From Embedded ARM CPU: query the status of all external hosts.                     |
| -f, --full                  | Run with query command for high verbosity level - valid from embedded ARM CPU only.                                                 |

## Example of mlxprivhost:

- Enabling Zero-Trust host (Full Host Restriction - Embedded ARM CPU Only):

```
mlxprivhost -d /dev/mst/mt41682_pciconf0 r --disable_rshim --
```

disable\_tracer --disable\_counter\_rd --disable\_port\_owner

- Disabling Zero-Trust host restriction (Embedded ARM CPU Only):
- Query the status of the host\hosts (the full ag valid for embedded ARM CPU Only):

```
mlxprivhost -d /dev/mst/mt41682_pciconf0 p
```

```
mlxprivhost -d /dev/mst/mt41682_pciconf0 q --full Host configurations -------------------host index : 0 1 2 3 level : PRIVILEGED PRIVILEGED PRIVILEGED PRIVILEGED Port functions status: -----------------------disable_rshim : FALSE FALSE FALSE FALSE disable_tracer : FALSE FALSE FALSE FALSE disable_port_owner : FALSE FALSE FALSE FALSE disable_counter_rd : FALSE FALSE FALSE FALSE
```

## mlxtokengenerator - Token Creation Tool

The mlxtokengenerator tool allows the user to create Token XML les automatically. The Token XML le will be lled with all the required data. The generated Token XML le is ready to be used for sign and installation commands.

## mlxtokengenerator Synopsis

```
# mlxtokengenerator [Options] <commands>
```

where:

| -d&#124;--dev <device>                             | Performs operation for a specied mst device   |
|----------------------------------------------------|-----------------------------------------------|
| -t&#124;--device_type <Switch/HCA/LinkX >          | Mst device type                               |
| -k&#124;--token_type <CS/DBG/CRCS/CR DT/RMCS/RMDT> | Token type                                    |
| -o&#124;--output_le <Path>                         | Path to output Token XML le                   |
| -f&#124;--debug_fw <Path>                          | Path to debug fw le                           |
| -v&#124;--version                                  | Displays version info                         |
| -h&#124;--help                                     | Displays help message                         |
| -p&#124;--tokens_dir <Path>                        | Path to a directory of tokens for aggregation |

Examples:

To create a CS token:

# mlxtokengenerator -d /dev/mst/mt4123\_pciconf0 -k CS -t HCA -o /tmp/cs\_token.xml generate\_token

To create a DBG token:

# mlxtokengenerator -d /dev/mst/mt4123\_pciconf0 -k DBG -t HCA -f /tmp/dbg\_fw.bin -o /tmp/dbg\_token.xml generate\_token

## mlxdpa - DPA Applications Sign Tool

The mlxdpa tool allows the user to sign DPA applications, which are given to the tool as part of a Host ELF le. In addition, mlxdpa allows the user to add or remove certicates from the DPA device. This is done by creating certicate containers and signing them.

The tool generates the signatures using a provided private key PEM le.

## Tool Requirements:

- Supported operating systems: Linux
- Supported platforms: x86-64, arm64

## mlxdpa Synopsis

# mlxdpa --host\_elf &lt;ELF file&gt; --cert\_chain &lt;certificate chain&gt; --private\_key &lt;key .pem file&gt; --output\_file &lt;output file path&gt; sign\_dpa\_apps

## Where:

| -e&#124;--host_elf              | Path to the Host ELF le containing DPA applications      |
|---------------------------------|----------------------------------------------------------|
| -c&#124;--cert_chain            | Path to a certicate chain le to embed in the crypto data |
| -p&#124;--private_key           | Path to a private key PEM le for signature generation    |
| -o&#124;--output_le             | Path to output signed Host ELF                           |
| -h&#124;--help                  | Show help message                                        |
| -v&#124;--version               | Show tool version                                        |
| --cert_chain_count <Hex number> | Number of certicates in the provided certicate chain     |

## Creating a Certicate Container

Container for adding a certicate:

mlxdpa --cert\_container\_type add -c &lt;.DER formatted certificate&gt; -o &lt;output path&gt; --life\_cycle\_priority &lt;Nvidia,OEM,User&gt;

## create\_cert\_container

Container for removing a certicate:

```
mlxdpa --cert_container_type remove [--cert_uuid <uuid of the certificate for removal>] [--remove_all_certs] -o <output path> --life_cycle_priority <Nvidia,OEM,User> create_cert_container
```

## Signing a Certicate Container

Container for adding a certicate:

```
mlxdpa --cert_container <container> -p < private key pem file> --keypair_uuid <uuid> --cert_uuid <uuid> --life_cycle_priority <Nvidia,OEM,User> -o <output path> sign_cert_container
```

Container for removing a certicate:

```
mlxdpa --cert_container <container> -p < private key pem file> --keypair_uuid <uuid> --life_cycle_priority <Nvidia,OEM,User> -o <output path> sign_cert_container
```

## Where:

| --cert_container                   | Path to a certicate container to sign             |
|------------------------------------|---------------------------------------------------|
| --cert_container_type <Add/Remove> | Type of a certicate container to create           |
| -c&#124;--certicate                | Path to a .DER formatted certicate                |
| --keypair_uuid                     | Key-pair UUID of the private key used for signing |
| --cert_uuid                        | Time base UUID generated right before signing     |

| --remove_all_certs                        | Remove all CA Certicates, provide with the sign_cert_remove command   |
|-------------------------------------------|-----------------------------------------------------------------------|
| --life_cycle_priority <Nvidia, OEM, User> | Life-cycle priority of a requested certicate container                |
| -o&#124;--output_le                       | Path to an output le                                                  |
| -p&#124;--private_key                     | Path to a private key PEM le for signature generation                 |

## mlxcableimgen - Cable Firmware Image Wrapper Generation Tool

The specications of a compatible cable hardware must be passed to the tool to create the image wrapper.

## mlxcableimgen Synopsis

mlxcableimgen -d &lt;OUI&gt; -p &lt;vendor pn&gt; -r &lt;vendor rev&gt; -w &lt;vendor hw major&gt; -m &lt;vendor fw major&gt; -n &lt;vendor fw minor&gt; -b &lt;vendor fw build&gt; -i &lt;fw image&gt; [-j &lt;vendor data&gt;] -o &lt;output path&gt; generate\_image

## Where:

| -d&#124;--vendor_ieee_id   | Vendor IEEE ID in Hex (6 characters)                                      |
|----------------------------|---------------------------------------------------------------------------|
| -p&#124;--vendor_pn        | Part number provided by vendor in ASCII (16 characters)                   |
| -r&#124;--vendor_rev       | Revision level for part number provided by vendor in ASCII (2 characters) |
| -w&#124;-- vendor_hw_major | Module hardware major revision in Hex (2 characters)                      |
| -m&#124;-- vendor_fw_major | Module rmware major revision in Hex (2 characters)                        |
| -n&#124;-- vendor_fw_minor | Module rmware minor revision in Hex (2 characters)                        |

| -b&#124;-- vendor_fw_build   | Module rmware build revision in Hex (4 characters)   |
|------------------------------|------------------------------------------------------|
| -i&#124;--image_path         | Path to FW image le                                  |
| -j&#124;-- vendor_data_path  | Path to vendor data le (optional)                    |
| -o&#124;--output_path        | Path to output image le                              |

## Debug Utilities

This section contains:

- fwtrace Utility
- mlxtrace Utility
- mlxptrace Utility
- mstdump Utility
- mlxi2c Utility
- i2c Utility
- mget\_temp Utility
- mlxdump Utility
- mlxmcg Utility
- pckt\_drop Utility
- mlxuptime Utility
- wqdump Utility
- mlxmdio Utility
- mlxreg Utility
- mlxlink Utility

- mlxfwstress Utility
- resourcedump Utility
- resourceparse Utility
- stedump Utility

## fwtrace Utility

The fwtrace utility extracts and prints trace messages generated by the rmware running on 5th generation (Group II) devices iRISCs.

These trace messages inform developers of software drivers about internal status, events, critical errors, etc. Trace messages generated by iRISCs are stored in the trace buer. The trace buer is located in host memory. The tool also supports mem free mode where it uses a device internal small buer.

By default, the rmware does not print trace messages. Please contact your FAE for more details on how to enable rmware tracing.

<!-- image -->

<!-- image -->

## Note

When using secure rmware, the user needs to validate that the value "1" is set to /sys/kernel/debug/tracing/events/mlx5/fw\_tracer/enable.

As of MFT v4.30.0, fwtrace can extract events from secure devices (for supported Firmware versions) using mlxptrace utility and without the need of mlx5 driver. fwtrace will automatically use the new capabilities if the device supports it.

## Note

Memory mode on 5th generation (Group II) devices is supported only by PCI mst devices.

<!-- image -->

## Note

For the tool to properly work with Inband devices, both the MFT and the Firmware must be updated to the latest (MFT version 4.18.0 and above, and Firmware version XX.32.1xxx and above).

## fwtrace Usage

1. Start the mst driver (mst start or mst restart)
2. Enter the following command:

```
# fwtrace [options...]
```

## where

| -h&#124;--help        | Print this help message and exit                                                                                                                                                                                                                      |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| -d&#124;--device      | mst device name                                                                                                                                                                                                                                       |
| -f&#124;-- fw_strings | Fw strings db le containing the FW strings                                                                                                                                                                                                            |
| -- tracer_mode        | Tracer mode [FIFO &#124; MEM]                                                                                                                                                                                                                         |
| --real_ts             | Print real timestamps in [hh:mm:ss:nsec] format                                                                                                                                                                                                       |
| -i&#124;--irisc       | iRISC name (See below for full list of irisc names)                                                                                                                                                                                                   |
| -t&#124;--tile        | Allow the user to specify which tile events he would like to see. # "1.all" will enable risc1 in all tiles. # "1" will be treated like "1.all" # "all" will be treated like all.all # "all.1" will enable all iriscs in tile 1 # .1 is invalid input. |
| -a&#124;--apu         | If enabled, tool will show APU events.                                                                                                                                                                                                                |

| -- include_phy_ uc    | If enabled, tool will also show phy_uc events related to the enabled riscs (main / tiles)                       |
|-----------------------|-----------------------------------------------------------------------------------------------------------------|
| --keep_cfg            | If enabled, the FWtrace will not delete the temporary cfg le (if one was created during the current run)        |
| -s&#124;--stream      | Run in streaming mode                                                                                           |
| -c&#124;--cfg         | Hardware tracer events cfg le                                                                                   |
| -n&#124;--snapshot    | Take events snapshot - this assumes previous FW congurations                                                    |
| -S&#124;--buf_size    | Hardware tracer MEM buer size in [MB]                                                                           |
| --dump                | Dump le name                                                                                                    |
| -m&#124;--mask        | Trace class mask, use "+" to enable multiple classes or use integer format, e.g: -m class1+class2+... or 0x0000 |
| -l&#124;--level       | Trace level                                                                                                     |
| --log_delay           | Firmware tracer log delay in uSec                                                                               |
| v&#124;--version      | Print tool's version and exit                                                                                   |
| --gvmi                | Global virtual machine interface                                                                                |
| -- ignore_old_e vents | Ignore collecting old events                                                                                    |
| -- mem_access         | Memory access method: OB_GW, VMEM, UDRIVER                                                                      |
| -- keep_runnin g      | Keep the hardware tracer unit running after exit                                                                |
| --cong_only           | Congure tracer and exit                                                                                         |
| -- fw_cfg_only        | Skip HW cong and only congure FW events (default=o)                                                             |

Device Specic Info:

To view device specic information, run

Example:

"fwtrace -d &lt;mst\_dev&gt; -h".

```
fwtrace -d /dev/mst/mt4123_pciconf0 -i all -s -l 0 -m 0xFFFFFFFF -I- Found FW string db cache file, going to use it Got ownership successfully! mlxtrace -d /dev/mst/mt4123_pciconf0 -m MEM --skip_ownership -c /tmp/itrace_2946580.cfg -S -I-     Tracer Configuration: -I-     ===================== -I-     Mode                                      : Collector -I-     Activation Mode                           : Memory Mode -I-     Memory Access Method                      : NA -I-     Configuration File Path                   : /tmp/itrace_2946580.cfg -I-     Output file (Trace File) Path             : mlxtrace.trc -I-     User Buffer Size                          : NAMBytes -I-     Use Stream Mode                           : YES -I-     Configure Only                            : NO -I-     Only Snapshot (Skip Configuration Stage)  : NO -I-     Ignore old events                         : NO -I-     Continuous fill                           : NO -I-     Print timestamp in hh:mm:ss:nsec format : NO -I-     Output file for streaming                 : STDOUT -I-     Delay between samples                     : 0usec -I-     Stop tracer after exit                    : YES -I-     =============================================== -I-     Tracer ownership is already taken or skipped -I-     Device is: ConnectX6 -I-     Configuring Tracer... -I-     Invalidating kernel buffer... (Press ^C to skip) -I-     Done -I-     Tracer was configured successfully Device frequency: 430MHz -I-     Starting event streaming... #time stamp, unreliable, lost, missing TS, event name Reading new events...
```

```
512458354925 I3              in pll_management_handler. freq_in = 3 . 512458355201 I3              in pll_management_handler. set pll 0 in center pll 0 to state 0 . 512458355749 I3              in pll_management_handler. freq_in = 3 . 512458356030 I3              in pll_management_handler. set pll 1 in center pll 0 to state 0 . 512458356583 I3              in pll_management_handler. freq_in = 3 . 512458356865 I3              in pll_management_handler. set pll 2 in center pll 0 to state 3 . . . .
```

## mlxtrace Utility

The mlxtrace utility is used to congure and extract HW events generated by dierent units in NVIDIA devices. The utility generates a dump ".trc" le which contains HW events that assist us with debug, troubleshooting and performance analysis. Events can be stored in host memory if driver is up or in a small on-chip buer (always available) depending on the utility running mode. In order to run the utility it's required to have a conguration le rst, this le should be provided by the NVIDIA representative.

A dump le "mlxtrace.trc" will be generated by end of run (le name can be controlled by "o" ag), this le should be sent to the NVIDIA representative for further diagnostics/troubleshooting.

<!-- image -->

## Note

Memory mode on 5th generation (Group II) devices is supported only by PCI mst devices. Memory mode is supported in Windows, as well as in Linux.

## Note

For the tool to properly work with Inband devices, both the MFT and the Firmware must be updated to the latest (MFT version 4.18.0 and above, and Firmware version XX.32.1xxx and above).

## mlxtrace Usage

1. The mst driver must be started prior to running the mlxtrace tool.
2. For MEM buer mode driver must be "loaded" also.
3. Enter the following command:

```
mlxtrace [options]
```

## Options

| -h, --help    | Print help and exit             |
|---------------|---------------------------------|
| -v, --version | Print version (default=o)       |
| -p, --parse   | Move to parser mode (default=o) |

Mode: CollectMode

| -d, -- device=MstDev         | Mst device                                                                                                 |
|------------------------------|------------------------------------------------------------------------------------------------------------|
| -m, --mode=Mode              | Activation mode: FIFO - HW BUFFER , MEM - KERNEL BUFFER (possible values="FIFO", "MEM")                    |
| -a, -- mem_access=Me mMethod | Memory access method: OB_GW, VMEM, UDRIVER, PERFMON (possible values="OB_GW"/ "VMEM"/ "UDRIVER" "PERFMON") |
| --gvmi                       | Global virtual machine interface                                                                           |
| -c, --cfg=CfgFile            | Mlxtrace conguration le                                                                                    |

| -o, -- trc_le=TrcPath           | Output TRC le path (default=`mlxtrace.trc')                                                  |
|---------------------------------|----------------------------------------------------------------------------------------------|
| -C, --cong_only                 | Congure tracer and exit (default=o)                                                          |
| -b, --backpressure              | Enable "Allow_backpressure" for all supported hardware events (default=o)                    |
| -n, --snapshot                  | Take events snapshot - This assumes previous run with -- cong_only (default=o)               |
| -s, -- buf_size=BufSize         | User buer size [MB] (default=`1')                                                            |
| -S, --stream                    | Don't save events to le parse it immediately (default=o)                                     |
| -- ignore_old_events            | Ignore collecting old events in MEM mode (default=o)                                         |
| -g, -- continuous_ll            | Do not stop recording (stopping only with ^C), keep lling user's buer cyclically (default=o) |
| -- sample_delay=Del ay          | Delay between samples when polling new events in [usec] (default=`0')                        |
| --keep_running                  | Keep the HW tracer unit running after exit (default=o)                                       |
| -- enable_limiting_e very_chunk | Limit the HW tracer after reading every chunk (default=o)                                    |
| --fw_cfg_only                   | Skip HW cong and only congure FW events (default=o)                                          |
| --skip_ownership                | Skip taking ownership (default=o)                                                            |

Mode: ParseMode

| -i, --input=TrcFile   | Input le (default=`mlxtrace.trc')                                             |
|-----------------------|-------------------------------------------------------------------------------|
| --csv_mode            | Enable csv output format (default=o)                                          |
| --print_ts            | Print timestamp events (default=o)                                            |
| -r, --real_ts         | Print real timestamps in [hh:mm:ss.nsec] format (default=o)                   |
| --print_raw           | Print event bytes in each line header (default=o)                             |
| -- ts_format=format   | Choose printed TS format hex/dec (possible values="hex", "dec" default=`dec') |
| --print_delta         | Enable printing delta between events (in cycles) (default=o)                  |

| -f, -- print_le=FilePath   | Print parsed event to the given le and not to stdout   |
|----------------------------|--------------------------------------------------------|
| --enable_db_check          | Enable events DB checks (default=o)                    |

## Examples:

Choose the suitable .cfg le depending on the device you are using, and run the following command to generate a .trc le:

```
# mlxtrace -d /dev/mst/mt4123_pciconf0 -c ConnectX6.cfg -m MEM -o ConnectX6.trc
```

To generate a .trc le with a maximal size of 100 MB, run the following command:

```
# mlxtrace -d /dev/mst/mt4123_pciconf0 -c ConnectX6.cfg -m MEM -s 100 -o ConnectX6.trc
```

## mlxptrace Utility

The mlxptrace utility is used to congure and extract FW events generated by dierent units in NVIDIA devices.

This utility was added in MFT v4.30 to provide solutions for supported secured devices with the need of debug token.

- The utility is only supported in Linux environment
- It is recommended to run the tool via fwtrace and not directly from command line
- the tool has similar interface to the mlxtrace and same .cfg les can be used for both tools. (for more information please review the mlxtrace utility)

## mlxptrace Usage

1. The mst driver must be started prior to running the mlxptrace tool.

## 2. Enter the following command:

mlxptrace [options]

## Options:

| -h, --help               | Print help and exit                                                                                        |
|--------------------------|------------------------------------------------------------------------------------------------------------|
| -p, --parse              | Move to parser mode (default=o)                                                                            |
| -d, -- device=MstDe v    | Mst device                                                                                                 |
| -m, -- mode=Mode         | Currently only FIFO mode is supported (possible values are "FIFO", "MEM" for compatibility with mlxtrace). |
| --gvmi                   | Global virtual machine interface                                                                           |
| -c, -- cfg=CfgFile       | mlxtrace conguration le                                                                                    |
| -o, -- trc_le=TrcPat h   | Output TRC le path (default=`mlxtrace.trc')                                                                |
| -C, -- cong_only         | Congure tracer and exit (default=o)                                                                        |
| -n, --snapshot           | Take events snapshot - This assumes previous run with -- cong_only (default=o)                             |
| -s, -- buf_size=BufSi ze | User buer size [MB] (default=`1')                                                                          |
| -S, --stream             | Don't save events to le parse it immediately (default=o)                                                   |
| -- ignore_old_eve nts    | Ignore collecting old events in MEM mode (default=o)                                                       |
| -g, -- continuous_ll     | Do not stop recording (stopping only with ^C), keep lling user's buer cyclically (default=o)               |
| --keep_running           | Keep the HW tracer unit running after exit (default=o)                                                     |
| --fw_cfg_only            | Skip HW cong and only congure FW events (default=o)                                                        |
| -- skip_ownershi         | Skip taking ownership (default=o)                                                                          |

| p                    |                                                              |
|----------------------|--------------------------------------------------------------|
| -i, -- input=TrcFile | Input le (default=`mlxtrace.trc')                            |
| --csv_mode           | Enable csv output format (default=o)                         |
| --print_ts           | Print timestamp events (default=o)                           |
| --print_raw          | Print event bytes in each line header (default=o)            |
| --ts_format          | Switch printed TS format to hex, default=dec                 |
| --print_delta        | Enable printing delta between events (in cycles) (default=o) |

## mstdump Utility

The mstdump utility dumps device internal conguration registers. The dump le is used by the Support team for hardware troubleshooting purposes. It can be applied on all NVIDIA devices.

<!-- image -->

<!-- image -->

## Note

For the tool to properly work with Inband devices, both the MFT and the Firmware must be updated to the latest (MFT v4.18.0 &amp; rmware vXX.32.1014).

## Note

If ConnectX-4 adapter card is used as an Inband device, for the tool to work properly, you need to use MFT 4.17.0.

## mstdump Usage

To run mstdump:

```
# mstdump [-full] <mst device> > <dump file>_FW_VERSION
```

where the -full ag dumps all internal registers

positional arguments:

| device   | The device name   |
|----------|-------------------|

optional arguments:

| -h, --help                    | show help message and exit                     |
|-------------------------------|------------------------------------------------|
| -v, -version, --version       | show program's version number and exit         |
| -full, --full                 | Dump more expanded list of addresses           |
| -ignore_fail, --ignore_fail   | Continue dumipng, even if some addresses fails |
| -c CSV, -csv CSV, --csv CSV   | Database path                                  |
| --cause address.oset          | Specify address and oset                       |
| --i2c_secondary I2C_SECONDARY | I2C secondary [0-127]                          |

## Example:

```
[root @mymach ]# mstdump /dev/mst/mt4099_pci_cr0 > mt4099_12_16_2600.dmp
```

This dumps the internal conguration data of the device into the mt4099.dmp le.

## mlxi2c Utility

The mlxi2c utility provides a way to route the I2C bus to 4th generation (Group I) switches.

## mlxi2c Usage

The mst driver must be started prior to running mlxi2c.

## To start mlxi2c:

1. Start the mst driver (mst start or mst restart). Note: This step in not required in Windows.
2. Run mlxi2c with the following command line syntax:

```
# mlxi2c [switches...] <command> [parameters...]
```

## Switches Options

| -d <device>                   | mst i2c device name default: "/dev/mst/mtusb-1" Aected commands: all   |
|-------------------------------|------------------------------------------------------------------------|
| -h                            | Print this help information                                            |
| -s, --i2c-secondary <address> | Change the I2C secondary address.                                      |
| -v                            | Print version and exit                                                 |

## Commands

| p <i2c_component>   | Route the i2c path to the indicated i2c component   |
|---------------------|-----------------------------------------------------|
| scan                | Scan the i2c slave addresses                        |

## Example:

Display the addresses of all I2C-accessible devices:

```
# mlxi2c -d /dev/mst/mtusb1 scan
```

## i2c Utility

The i2c utility provides low level access to the I2C bus on any NVIDIA switch platform, enabling the user to read or write data.

## i2c Usage (Advanced Users)

The mst driver must be started prior to running i2c tool.

To start i2c:

1. Start the mst driver (mst start or mst restart). Note: This step in not required in Windows.
2. Run i2c with the following command line syntax:

```
# i2c [OPTIONS] <device> <cmd> <i2c_addr> <addr> [<data>]
```

## where:

| -h               | Prints this message.                                                                                                                         |
|------------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| -a <addr_wi dth> | Sets address width (in bytes) to the specied value. May be 0, 1, 2 or 4. Default: 1.                                                         |
| -d <data_wi dth> | Sets data width (in bytes) to the specied value. May be 1, 2 or 4s. Default is 1.                                                            |
| -x <data_le n>   | Presents each byte of data as two hexadecimal digits (such as 013C20343B). Note that this option is mutually exclusive with the "-d" option. |

The remaining parameters are:

| <device>    | Valid mst device.                                                                                                                           |
|-------------|---------------------------------------------------------------------------------------------------------------------------------------------|
| <cmd>       | Command. May be "r[ead]" or "w[rite]".                                                                                                      |
| <i2c_addr > | I2C slave address.                                                                                                                          |
| <addr>      | Address (of length addr_width) inside I2C target device to read/write operation. Note that the <addr> value is ignored if <addr_witdh> = 0. |
| <data>      | Data (bytes of length data_width) to write to target device.                                                                                |

## Note

All parameters are interpreted as hexadecimal values.

Examples:

Read two bytes from address 0 of target I2C slave address 0x56:

```
# i2c -a 2 -d 2 /dev/mst/mtusb1 r 0x56 0x00 0000
```

Write two bytes to the address above then read them:

```
# i2c -a 2 -d 2 /dev/mst/mtusb1 w 0x56 0x00 0x1234 # i2c -a 2 -d 2 /dev/mst/mtusb1 r 0x56 0x00 3412
```

Read (as separate) 16 bytes in hexadecimal format starting from address 0 of the target device above:

```
# i2c -a 2 -x 16 /dev/mst/mtusb1 r 0x56 0x00 12340000000000000000000000000000
```

## Exit Return Values

The following exit values are returned:

- 0 - successful completion
- &gt;0 - an error occurred

## mget\_temp Utility

The mget\_temp utility reads the hardware temperature from NVIDIA devices with temperature sensors (all NVIDIA devices) and prints the result in Celsius degrees.

## mget\_temp Usage

To run mget\_temp:

```
# mget_temp [OPTIONS]
```

where:

| -h                 | Print the help message.   |
|--------------------|---------------------------|
| -d <dev>           | mst device name.          |
| --version          | Display version info.     |
| -s <i2c-secondary> | I 2 C secondary address   |

Example on how to read a device temperature:

# mget\_temp -d /dev/mst/SW\_MT51000\_0002c903007e76a0\_lid-

## Note

mget\_temp utility reads the IC temperature, it does not support reading temperature from peripheral sensors on the board.

## mlxdump Utility

```
0x0002
```

The mlxdump utility dumps device internal conguration data and other internal data (such as counters, state machines).

The data can be used for hardware troubleshooting. It can be applied to all NVIDIA devices.

The tool has 3 run modes: [fast | normal | full] while the default is "fast", the "full" mode dumps all available data but might run slower than normal and fast modes.

The tool also can dump only ow steering information using the fsdump sub-command (See example below). The fsdump sub-command has the ag --type to specify the type of the ow steering: STE or FT or All.

The tool can dump only mstdump information using the mstdump sub-command (see example below). The mstdump sub-command has multiple ags: --full, i2c\_slave, cause\_addr and cause\_oset which enable the user to run with the needed parameters.

## mlxdump Usage

The mst driver must be started prior to running mlxdump tool.

```
mlxdump OPTION <command> [COMMAND OPTIONS] [-d|--device MstDevice] [-h|--help] [-v|--version]
```

where:

| -d&#124;--device MstDevice   | mst device name                                                                                                           |
|------------------------------|---------------------------------------------------------------------------------------------------------------------------|
| -h&#124;--help               | Show help message and exit                                                                                                |
| -v&#124;--version            | Show version and exit                                                                                                     |
| mstdump                      | Read mstdump information                                                                                                  |
| fsdump                       | Read Flow Steering information. Note: Reading ow steering information is supported in ConnectX-4 and above adapter cards. |
| snapshot                     | Dump everything                                                                                                           |

## Note

To view &lt;command&gt; related options please run: "mlxdump OPTION &lt;command&gt; -h"

Examples:

To generate "mlxdump.udmp" while running in fast mode:

# mlxdump -d /dev/mst/mt4117\_pciconf0 snapshot

To generate "mlxdump.udmp" while running in full mode:

# mlxdump -d /dev/mst/mt4117\_pciconf0 snapshot -m full

To generate "mlxdump\_13\_1\_2013.udmp" while running in normal mode:

# mlxdump -d /dev/mst/mt4117\_pciconf0 snapshot -m normal -o mlxdump\_13\_1\_2013.udmp

To generate ow steering information:

# mlxdump -d /dev/mst/mt4117\_pciconf0 fsdump --type=All --gvmi= 0

To generate mstdump information::

# mlxdump -d /dev/mst/mt4119\_pciconf0 mstdump

## mlxmcg Utility

The mlxmcg tool displays the current multicast groups and ow steering rules congured in the device. Target users: Developers of Flow Steering aware applications.

This tool dumps the internal steering table which is used by the device to steer Ethernet packets and Multicast IB packets to the correct destination QPs.

Each line in the table shows a single lter and a list of destination QPs. Packets that match the lter are steered to the list of destination QPs.

## Note

- mlxmcg is not supported against In-band device.
- mlxmcg is supported in ConnectX-3/ConnectX-3 Pro only.

## mlxmcg Usage

The mst driver must be started prior to running mlxmcg tool. To start mlxmcg:

1. [Optional for Windows OSs] Start the mst driver (mst start or mst restart).
2. Enter an mlxmcg command that complies with the following command syntax:

# mlxmcg [OPTIONS]

where:

| -h, --help   | Show this help message and exit   |
|--------------|-----------------------------------|

| -d DEV, --dev=DEV           | mst device to use, required                                                                  |
|-----------------------------|----------------------------------------------------------------------------------------------|
| -f FILE, --le=FILE          | MCG dump le to use (for debug). Used as input - no need for a device.                        |
| -p PARAMS, -- params=PARAMS | Mcg params, (MCG_ENTRY_SIZE, HASH_TABLE_SIZE, MCG_TABLE_SIZE), default is (64, 32768, 65536) |
| -q, --quiet                 | Do not print progress messages to stderr                                                     |
| -v, --version               | Print tool version                                                                           |
| -c, --hopcount              | Add hopCount column                                                                          |
| -a, --advanced              | Show all rules                                                                               |

This will display all the current multicast groups and ow steering rules congured in the device.

Example:

```
Command : mlxmcg -d /dev/mst/mt4099_pci_cr0 MCG table size: 64 K entries, Hash size: 32 K entries, Entry size: 64 B Progress: HHHHHLLLL Bucket Index ID Prio Proto DQP Port VLAN MAC SIP DIP I-MAC I-VLAN VNI L4 SPort DPort Next QPs 0 0 0 0 all -2 -- -- -- -- -- -- -- -- -- -- 1009c 11 af9 fee0 0 5000 IPv6 -- ff0e: 0000 : 0000 : 0000 : 0000 : 0000 :e000: 0001 - -- ---- -- --8012 SB e3f e3f 0 5000 L2 -2 --01 : 80 :c2: 00 : 00 :0e -- -- - -- -- -- -- -8012 40048 1139 1139 0 5000 L2 -2 --01 : 00 :5e: 00 : 00 : 01 -- -- - -- -- -- -- --8014 40048 26fc 26fc 0 5000 L2 -2 -- ff:ff:ff:ff:ff:ff -- -- - -- -- -- ----8018 40048 2a3e 2a3e 0 5000 L2 -2 --33 : 33 : 00 : 00 : 00 : 01 -- -- -- -- -- -- -- --801a 40048 4000 4000 0 0 all -2 -- -- -- -- -- -- -- -- -- -- 1009c 10 45d7 45d7 0 5000 L2 -1 --01 : 00 :5e: 00 : 00 :fb -- -- -- -- -- -- -- --8000 4004a
```

```
4af9 fef8 0 5000 IPv6 -- ff0e: 0000 : 0000 : 0000 : 0000 : 0000 :e000: 0001 -- ---- -- --8002 SB 4e3f 4e3f 0 5000 L2 -1 --01 : 80 :c2: 00 : 00 :0e -- -- -- -- -- -- -- --8002 4004a 5139 5139 0 5000 L2 -1 --01 : 00 :5e: 00 : 00 : 01 -- -- -- -- -- -- -- --8004 4004a 66fc 66fc 0 5000 L2 -1 -- ff:ff:ff:ff:ff:ff -- -- -- -- -- -- ----8008 4004a 6a3e 6a3e 0 5000 L2 -1 --33 : 33 : 00 : 00 : 00 : 01 -- -- -- -- -- -- -- --800a 4004a 734b 734b 0 5000 L2 -1 --33 : 33 :e0: 00 : 00 : 01 -- -- -- -- -- -- -- -- 800c 4004a Duplicated MCGS: Count 1000 1000 0 5000 L2 -2 --00 : 02 :c9: 00 : 00 : 02 -- -- -- -- -- -- -- --8015 40048 2048 4002 4002 0 5000 L2 -1 --00 : 02 :c9: 00 : 00 : 01 -- -- -- -- -- -- -- --8001 4004a 2046 16 Unique rules, 4108 Total Index QPs =================================================================== fee0 40054 40055 40056 40057 40058 40059 4005a 4005b 4005c 4005d 4005e 4005f 40060 40061 40062 40063 40064 40065 40066 40067 40068 40069 4006a 4006b 4006c 4006d 4006e 4006f 40070 40071 40072 40073 40074 40075 40076 40077 40078 40079 4007a 4007b =================================================================== fef8 40054 40055 40056 40057 40058 40059 4005a 4005b 4005c 4005d 4005e 4005f 40060 40061 40062 40063 40064 40065 40066 40067 40068 40069 4006a 4006b 4006c 4006d 4006e 4006f 40070 40071 40072 40073 40074 40075 40076 40077 40078 40079 4007a 4007b ===================================================================
```

## pckt\_drop Utility

The pckt\_drop utility corrupts the next transmitted packet from a ConnectX family adapter port.

## pckt\_drop Usage

Run the pckt\_drop with the following command line syntax:

| -d, -- device   | Specify the mst device to congure. ( Required .)                                                                 |
|-----------------|------------------------------------------------------------------------------------------------------------------|
| -h, --help      | Print this help screen and exit.                                                                                 |
| -m, -- mode     | Specify operating mode. Supported modes are: EDP : Inserts error on next transmitted data packet. (Default: EDP) |
| -p, --port      | Select which port to congure. Use `1'/`2' for port1/port2, respectively, or `b' for both. (Default: b)           |
| -v, -- version  | Print the application version and exit.                                                                          |

## Example:

```
# pckt_drop -d /dev/mst/mt4117_pciconf0 -p
```

```
1
```

The example above shows how to use the pckt\_drop to corrupt a packet from port 1.

## mlxuptime Utility

The mlxuptime is a rmware which prints NVIDIA devices' up time and measured/congured frequency.

## mlxuptime Usage

## mlxuptime [options]

where:

| -d <dev> -- device   | Mst device name                                                                        |
|----------------------|----------------------------------------------------------------------------------------|
| -s <time> -- sample  | Sampling interval for measuring frequency (default: 1 [sec])                           |
| -h --help            | Print help and exit                                                                    |
| -v --version         | Print tool version and exit                                                            |
| -f, -- force_sample  | Force sampling interval for measuring frequency. Default: Reading up time from device. |

Examples:

Print all info:

```
# mlxuptime -d /dev/mst/mt4117_pciconf0 Measured core frequency       : 427.099818 MHz Device up time                : 10 : 01 : 20.456344 [h:m:s.usec]
```

## wqdump Utility

The wqdump utility dumps device internal work queues. A work queue is an object containing a Queue Pair Context (QPC) which contains control information required by the device to execute I/O operations on that QP, and a work queue buer which is a virtuallycontiguous memory buer allocated when creating the QP.

The dumped data can be used for hardware troubleshooting. It can be applied on ConnectX adapter cards family and Connect-IB adapter devices.

<!-- image -->

wqdump on ConnectX-3 and ConnectX-3 Pro is not supported against in-band devices.

## wqdump Usage

The mst driver must be started prior to running the wqdump utility. To start the wqdump utility:

1. Start the mst driver (mst start or mst restart).
2. Run wqdump:

```
# WQDump <-d|--device DeviceName> <--source ContextType> [-gvmi Gvmi] [--qp ContextNumber] <--dump DumpType> [--fi StartIndex] [--num NumberOfItems] [-format Format] [--address Address] [--size Size] [-v|--version] [-h|--help] [--clear_semaphore] [--gw_access]
```

where:

| --d&#124;--device DeviceName   | Device name                                                                                                                                                                                                                                                                                                |
|--------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| --source ContextType           | Type of context to dump. Options are: Snd, Rcv, Cmp, Srq, Eqe, Connect-X3/Pro: MCG, 5th generation devices: MKC, SXDC, FullQp ConnectX-5: CMAS_QP_WQE, CMAS_QP_SWQ, CMAS_SRQ_WQE, CMAS_CQ_BUFF, CMAS_QP_DBR, CMAS_QP_SDB, CMAS_SRQ_DB, CMAS_CQ_DBR, CMAS_CQ_ARM, CMAS_EQ_BUFF, CMAS_TAG_MATCH. CMAS_INLINE |
| --gvmi Gvmi                    | Guest VM ID (5th generation devices)                                                                                                                                                                                                                                                                       |
| --qp ContextNumbe r            | Context number to dump                                                                                                                                                                                                                                                                                     |

| --dump DumpType      | Dump Type. Options are: WQ, QP, WQ_QP, ALL_QPC, ALL_VALID_QPNS, ICM   |
|----------------------|-----------------------------------------------------------------------|
| -- StartIndex        | Index of rst element to dump, (Default:0)                             |
| --num NumberOfItem s | Number of elements to dump from buer, (Default: keep reading)         |
| --format Format      | Output format: options are : text, raw, dw, (Default: text)           |
| --address Address    | Memory Address                                                        |
| --size Size          | Memory size in bytes                                                  |
| -v&#124;--version    | Show tool version and exit                                            |
| -h&#124;--help       | Show usage                                                            |
| -- clear_semapho re  | Force clear semaphore                                                 |
| --gw_access          | Force get QPC by GW access (Connect-X 3/Pro)                          |

## 4th Generation Device Examples:

Print all valid qpns

The example below will dump all valid qpns of type mcg context.

```
# wqdump -d /dev/mst/mt4099_pci_cr0 --source mcg --dump ALL_VALID_QPNS
```

Dump mcg qp

The example below will dump mcg context number 0x10.

```
# wqdump -d /dev/mst/mt4099_pci_cr0 --source mcg --dump QP -qp 0x10
```

Dump other qpns

The example below will dump snd context number 0x10 in a raw format.

```
# wqdump -d /dev/mst/mt4099_pci_cr0 --source snd --dump QP -qp 0x10 --format raw
```

Dump wq

The example below will dump send work queue buer number 0x42.

```
# wqdump -d /dev/mst/mt4099_pci_cr0 --source snd --dump wq -qp 0x42
```

Dump mcg qp by GW access

The example below will dump mcg context number 0x10 by GW access.

```
# wqdump -d /dev/mst/mt4103_pci_cr0 --source mcg --dump QP -qp 0x10 --gw_access
```

## 5th Generation Device Examples:

FullQp: The QP context of the Rcv and Snd with the common part. Note, FullQp does not have dump as WQ.

- Get opened contexts from the rst 20 indexes:

```
# wqdump -d /dev/mst/mt4117_pciconf0 --source FullQp --dump ALL_VALID_QPNS --num 20 Numbers of valid contexts (in the range 0x0 -0x13 ): index 0x00000003 index 0x00000006
```

```
index 0x00000007 index 0x0000000b index 0x0000000c index 0x00000013 -----------------------------------------Number of valid contexts: 6 -----------------------------------------
```

- Show the QP Context (RAW):

```
# wqdump -d /dev/mst/mt4117_pciconf0 --source FullQp --dump QP -qp 0x0000000b --format raw == Common Part (Not Connected) == 0 . 80000000 0000001e 05000000 00000000 1 . 70000000 00000000 00000000 00000000 2 . 0000000b 00ffffff 00000000 00000000 3 . 00000000 00000000 00000000 80010000 --------------------------Send Qpc gvmi 0000 QP Index 0000000b 0 . 80000000 0000001e 05000000 00000000 1 . 70000000 00000000 00000000 00000000 2 . 0000000b 00ffffff 00000000 00000000 3 . 00000000 00000000 00000000 80010000 --------------------------== Responder Part (Not Connected (mac)) == Recv Qpc gvmi 0000 QP Index 0000000b 0 . b8eccd02 00000000 d8f5cd02 00000000 1 . d0010000 00000000 40000000 00000000 2 . e0e03903 00000000 f0e03903 00000000 3 . 00000000 00000000 00000000 00000000 --------------------------
```

SRQ

- Opened QPs:
- Dump WQs:

```
# wqdump -d /dev/mst/mt4115_pciconf0 --source Srq --dump all_valid_qpns Numbers of valid contexts (in the range 0x0 -0xffffff ): gvmi 0x0000 index 0x00000060 gvmi 0x0000 index 0x00000061 gvmi 0x0000 index 0x00000066
```

```
0x00000066 # wqdump -d /dev/mst/mt4117_pciconf0 --source Srq --dump wq --qp 0x60 [Element Index 0 ] -------------- SRQ Next ------------------next_wqe_index : 0x1 signature : 0x0 -------------- scatter entry ( 0 ) ---------------byte_count : 0x0 wqe_inline : 0x0 local_key : 0x0 local_address_63_32 : 0x0 local_address_31_0 : 0x0 [Element Index 0x1 ] -------------- SRQ Next ------------------next_wqe_index : 0x0 signature : 0x0 -------------- scatter entry ( 0 ) ---------------byte_count : 0x0 wqe_inline : 0x0 local_key : 0x0 local_address_63_32 : 0x0
```

```
local_address_31_0 : 0x0
```

## CMAS

- Opened contexts from some CMAS type (CMAS\_EQ\_BUFF for ex):
- Dump raw data:

```
#wqdump -d /dev/mst/mt4119_pciconf0 --source CMAS_EQ_BUFF --dump ALL_VALID_QPNS Numbers of valid contexts (in the range 0x0 -0xffffff ): gvmi 0x0000 index 0x00000002 gvmi 0x0000 index 0x00000010 gvmi 0x0000 index 0x00000011 gvmi 0x0000 index 0x00000012 gvmi 0x0000 index 0x00000013 gvmi 0x0000 index 0x00000014 gvmi 0x0000 index 0x00000015
```

```
# wqdump -d /dev/mst/mt4119_pciconf0 --source CMAS_EQ_BUFF --dump QP --qp 0x15 --format raw CMAS gvmi 0000 CMAS Index 00000015 0 . 80000002 00000000 00000000 e4f80000 1 . 00000000 00000000 00000000 00000000 2 . 00000000 00000000 00000000 00000000 3 . 00000000 00000000 00000000 00000000 --------------------------
```

## mlxmdio Utility

The mlxmdio tool is used to read/write MDIO registers (Clause 45) on Boards with externally managed PHY.

## mlxmdio Usage

To run mlxmdio, use the following line:

```
# mlxmdio -d mst_dev -m phy_addr:dev_addr -g mdio_gw -a addr[:data] [-r size] [-w input_file]
```

where:

| -d <device>       | mst device                                                                                                                      |
|-------------------|---------------------------------------------------------------------------------------------------------------------------------|
| -m <mdio_id>      | The mdio id of the target device in phy_addr:dev_addr format.                                                                   |
| -a <addr[:dat a]> | Access a single MDIO reg. If data is specied, the reg is written, Otherwise, it is read. Addr and data should be in hex format. |
| -g <mdio_gw >     | Select which mdio gateway <0..10> to use.                                                                                       |
| -c <clause>       | Select which clause to use: 22: clause 22. 45: clause 45 (Default).                                                             |
| -r <size>         | Read a block of <size> 16-bit words (max size 64)                                                                               |
| -w <input_l e>    | Write a block from <input_le>. Every line of input le should be addr:data in hex.                                               |
| -h                | Show usage.                                                                                                                     |
| -v                | Show tool version.                                                                                                              |

## Methods for Sending MDIO Transactions

mlxmdio will attempt to send the MDIO transaction through a rmware interface if supported (on supported devices only). The mdio gateway values should be in the range of 0..10.

## Note

Sending MDIO transactions via FW requires specication of the PCI device.

Example:

To read mlxmdio register, run the following command:

```
# mlxmdio -d /dev/mst/mt4123_pciconf0 -m 0x7 : 0x1 -a 0x0 -g 6
```

To write mlxmdio register, run the following command:

```
# mlxmdio -d /dev/mst/mt4123_pciconf0 -m 0x7 : 0x1 -a 0x0 : 0x0124 -g 6
```

To read block of 5 sequential operations through mlxmdio register, run the following command:

```
# mlxmdio -d /dev/mst/mt4123_pciconf0 -m 0x7 : 0x1 -a 0x14 -g 6 -r 5 0x0014 : 0x0010 0x0015 : 0x0003 0x0016 : 0x0030 0x0017 : 0x0040 0x0018 : 0x0050
```

## Note

```
The address of the beginning of the block should be provided with the "-a" ag (e.g., -a 0x14 ).
```

To write block of operations through mlxmdio register, run the following command:

```
# mlxmdio -d /dev/mst/mt4123_pciconf0 -m 0x7 : 0x1 -g 6 -w input.txt
```

## Note

Every line of the input le should be formatted as addr:data in hex. The address of every line is not necessarily in a sequential order.

An example of the input le:

0x0017:0x0040

0x0014:0x0010

0x0015:0x0003

0x0018:0x0050

0x0016:0x0030

## mlxreg Utility

The mlxreg utility allows users to obtain information regarding supported access registers, such as their elds and attributes. It also allows getting access to register data from rmware and setting access register data on rmware.

Registers can be get/set in unknown (RAW) mode by providing register ID and length.

<!-- image -->

## Note

Unknown (RAW) mode is risky as no checks are performed, please consult with Support before using it.

## mlxreg Usage

mst driver must be started prior to running mlxreg tool.

Some access registers depend on setup conguration such as link up/down. Invalid setup may cause failures.

To run mlxreg, use the following line:

```
mlxreg [options]
```

where:

| -h &#124;--help                | Displays help message.                                     |
|--------------------------------|------------------------------------------------------------|
| -v &#124;--version             | Displays version info.                                     |
| -d &#124;--device <device>     | Performs operation for a specied mst device.               |
| -a &#124;--adb_le <adb_le>     | An external ADB le                                         |
| --reg_name <reg_name>          | Known access register name                                 |
| --reg_id <reg_ID>              | Access register ID                                         |
| --reg_len <reg_length>         | Access register layout length (bytes)                      |
| -i &#124;--indexes <idxs_vals> | Register indexes                                           |
| -g &#124;--get                 | Register access GET                                        |
| -s &#124;--set <reg_dataStr>   | Register access SET                                        |
| --show_reg <reg_name>          | Prints the elds of a given reg access (must have reg_name) |
| --show_regs                    | Prints all available access registers                      |

| --yes                           | Non-interactive mode, answer yes to all questions                              |
|---------------------------------|--------------------------------------------------------------------------------|
| --i2c_secondary <i2c_secondary> | I 2 C secondary address                                                        |
| -w &#124;--overwrite            | Set only specied elds, set unspecied elds to zero (only valid for SET command) |

## Examples:

Show all available access registers (the example below shows a sample of the whole list):

```
mlxreg -d /dev/mst/mt4115_pciconf0 --show_regs Available Access Registers =================================================================== CWTP CWTPM MCIA MLCR MPCNT MPEIN NCFG PAOS PDDR PMDR PMLP PPAOS PPCNT PPLM PPLR PPRT PPTT PTAS PTYS ROCE_ACCL SBCM SBDCR
```

```
SBPM SBPR SBSR SLRG SLRP SLTP ......
```

Query a single access register (PAOS):

```
mlxreg -d /dev/mst/mt4115_pciconf0 --show_reg PAOS Field Name | Address (Bytes) | Offset (Bits) | Size (Bits) | Access =================================================================== oper_status  | 0x00000000 | 0 | 4 | RO admin_status | 0x00000000 | 8 | 4 | RW local_port   | 0x00000000 | 16 | 8 | INDEX swid         | 0x00000000 | 24 | 8 | INDEX e            | 0x00000004 | 0 | 2 | RW ee           | 0x00000004 | 30 | 1 | WO ase          | 0x00000004 | 31 | 1 | WO ===================================================================
```

Note: There might be indexes in access register elds that must be provided when setting or getting data.

Get access register data (PAOS with indexes: local port 1, swid 0):

```
mlxreg -d /dev/mst/mt4115_pciconf0 --reg_name PAOS --get -indexes "local_port=0x1,swid=0x0" Field Name | Data ============================= oper_status  | 0x00000001
```

```
admin_status | 0x00000001 local_port   | 0x00000001 swid         | 0x00000000 e            | 0x00000000 ee           | 0x00000000 ase          | 0x00000000 =============================
```

Set access register data (PAOS with indexes: local\_port 1 swid 0x0 and data: e 1):

```
mlxreg -d /dev/mst/mt4115_pciconf0 --reg_name PAOS --indexes "local_port=0x1,swid=0x0" --yes --set "e=0x1" You are about to send access register: PAOS with the following data: Field Name | Data ============================= oper_status  | 0x00000002 admin_status | 0x00000001 local_port   | 0x00000001 swid         | 0x00000000 e            | 0x00000001 ee           | 0x00000000 ase          | 0x00000000 ============================= Do you want to continue ? (y/n) [n] : y Sending access register...
```

Get access register data (PAOS (0x5006) in unknown mode (RAW) with indexes: local\_port=0x1 swid=0x0):

```
mlxreg -d /dev/mst/mt4115_pciconf0 --reg_id 0x5006 --reg_len 0x10 --indexes "0x0.16:8=0x1,0x0.24:8=0x0" --get Address    | Data
```

```
======================= 0x00000000 | 0x00010101 0x00000004 | 0x00000000 0x00000008 | 0x00000000 0x0000000c | 0x00000000 =======================
```

Set access register data (PAOS in unknown mode (RAW) with indexes: local\_port=0x1 swid=0x0 and data e 1):

```
mlxreg -d /dev/mst/mt4115_pciconf0 --reg_id 0x5006 --reg_len 0x10 --indexes "0x0.16:8=0x1,0x0.24:8=0x0" --yes --set "0x4.0:2=0x1" You are about to send access register id: 0x5006 with the following data: Address    | Data ======================= 0x00000000 | 0x00010102 0x00000004 | 0x00000001 0x00000008 | 0x00000000 0x0000000c | 0x00000000 ======================= Do you want to continue ? (y/n) [n] : y Sending access register...
```

## mlxlink Utility

The mlxlink tool is used to check and debug link status and related issues. The tool can be used on dierent links and cables (passive, active, transceiver and backplane).

## Note

- In order for mlxlink to function properly, make sure to update the rmware version to the latest version.

- mlxlink is intended for advanced users with appropriate technical background.
- Do not use mlxlink to disable the port connecting between the host and the unmanaged switch using ('--port\_state dn') ag.
- mlxlink errors, warnings and notes are printed on stderr console.
- Setting the speeds (50GbE, 100GbE and 200GbE) for the new devices (NVIDIA ConnectX-6 and above, NVIDIA Quantum switches and above) requires specifying the number of lanes for the speed: mlxlink -d &lt;dev&gt; --speeds [50G\_2X | 50G\_1X | 100G\_2X | 100G\_4X | 200G\_4X ].
- In ConnectX-7 and later cards, conguring the loopback can be applied when the link is fully down (not in polling state).

## mlxlink Usage

To run mlxlink:

mlxlink [OPTIONS]

where:

Options:

| -h &#124;--help               | Display help message.                                                    |
|-------------------------------|--------------------------------------------------------------------------|
| -v &#124;--version            | Display version info.                                                    |
| -d &#124;--device <device>    | Perform operation for a specied mst device                               |
| -p &#124;--port <port_number> | Port Number                                                              |
| --port_type <port_type>       | Port Type [NETWORK(Default)/PCIE/OOB]                                    |
| --depth <depth>               | Depth level of the DUT of some hierarchy (valid for PCIe port type only) |

| --pcie_index <pcie_index>   | PCIe index number (Internal domain index) (valid for PCIe port type only)   |
|-----------------------------|-----------------------------------------------------------------------------|
| --node <node>               | The node within each depth (valid for PCIe port type only)                  |
| --json                      | Print the output in JSON format                                             |

## Queries:

| --show_links                    | Show valid PCIe links (valid for PCIe port type only)                                                   |
|---------------------------------|---------------------------------------------------------------------------------------------------------|
| -m &#124;--show_module          | Show Module Info                                                                                        |
| -c &#124;--show_counters        | Show Physical Counters and BER Info                                                                     |
| -e &#124;--show_eye             | Show Eye Opening Info                                                                                   |
| --show_fec                      | Show FEC Capabilities                                                                                   |
| --show_serdes_tx                | Show Transmitter Info                                                                                   |
| --show_tx_group_map <group_num> | Display all label ports mapped to group <group_num> (for NVIDIA Spectrum-2 and NVIDIA Quantum devices). |
| --show_device                   | General Device Info                                                                                     |
| --show_ber_monitor              | Show BER Monitor Info. Note: The ag is not supported in HCAs.                                           |
| --show_external_phy             | Show External PHY Info Note: The ag is supported in NVIDIA Spectrum switch systems only.                |

## Commands:

| -a &#124;--port_state <port_state>   | -a &#124;--port_state <port_state>   | Congure Port State [UP(up)/DN(down)/TG(toggle)]                                                                                                                                  |
|--------------------------------------|--------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| -s &#124;--speeds <speeds>           | -s &#124;--speeds <speeds>           | Congure Speeds [speed1,speed2,...]                                                                                                                                               |
|                                      | --link_mode_force                    | Congure Link Mode Force (Disable AN)                                                                                                                                             |
| -l &#124;--loopback <loopback>       | -l &#124;--loopback <loopback>       | Congure Loopback Mode [NO(no loopback)/RM(phy remote Rx-to-Tx loopback)/PH(internal phy Tx-to-Rx loopback)/EX(external loopback connector needed)/LL(link layer local loopback)] |
| -k &#124;--fec <fec_override>        | -k &#124;--fec <fec_override>        | Congure FEC [AU(Auto)/NF(No- FEC)/FC(FireCode FEC)/ RS(RS-FEC)]/LL(LL-                                                                                                           |

|                            |                                     | RS-FEC)/DF-RS(Interleaved_RS-FEC)/DF- LL(Interleaved_LL_RS-FEC)]                                                                                                      |
|----------------------------|-------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|                            | --fec_speed <fec_speed>             | Speed to Congure FEC [100G/50G/25G/...] (Default is Active Speed)                                                                                                     |
| --serdes_tx <params>       | --serdes_tx <params>                | Congure Transmitter Parameters [polarity,ob_tap0,...]                                                                                                                 |
|                            | --serdes_tx_lane <transmitter_lane> | Transmitter Lane to Set (Optional - Default All Lanes)                                                                                                                |
|                            | --database                          | Save Transmitter Conguration for Current Speed Permanently (Optional)                                                                                                 |
|                            | --tx_params_override                | Set the parameters according to Data Base only, otherwise it will be set according to the best possible conguration chosen by the system (e.g. KR-startup) (Optional) |
| --tx_group_map <group_num> | --tx_group_map <group_num>          | Map ports to group <group_num> (for NVIDIA Spectrum-2 and NVIDIA Quantum devices)                                                                                     |
|                            | --ports <ports>                     | Ports to be mapped [1,2,3,4..]                                                                                                                                        |
| --test_mode <prbs_mode>    | --test_mode <prbs_mode>             | Physical Test Mode Conguration [EN(enable)/DS(disable)/TU(perform tuning)]                                                                                            |
|                            | --rx_prbs <rx_prbs_mode>            | RX PRBS Mode [PRBS31(Default)/PRBS7/...] (Optional - Default PRBS31)                                                                                                  |
|                            | --tx_prbs <tx_prbs_mode>            | TX PRBS Mode [PRBS31(Default)/PRBS7/...] (Optional - Default PRBS31)                                                                                                  |
|                            | --rx_rate <rx_lane_rate>            | RX Lane Rate [EDR(Default)/25G/10G/...] (Optional - Default 25G)                                                                                                      |
|                            | --tx_rate <tx_lane_rate>            | TX Lane Rate [EDR(Default)/25G/10G/...] (Optional - Default 25G)                                                                                                      |
|                            | --invert_tx_polarity                | PRBS TX polarity inversion (Optional - Default No Inversion)                                                                                                          |
|                            | --invert_rx_polarity                | PRBS RX polarity inversion (Optional - Default No Inversion)                                                                                                          |
|                            | --lanes                             | PRBS lanes to set (one or more lane separated by comma)[0,1,2,...] Optional: Default all lanes                                                                        |

| -b &#124;--ber_collect <csv_le>   | -b &#124;--ber_collect <csv_le>                     | -b &#124;--ber_collect <csv_le>                     | -b &#124;--ber_collect <csv_le>                     | Port Extended Information Collection [CSV File]                                           |
|-----------------------------------|-----------------------------------------------------|-----------------------------------------------------|-----------------------------------------------------|-------------------------------------------------------------------------------------------|
| --amber_collect <csv_le>          | --amber_collect <csv_le>                            | --amber_collect <csv_le>                            | --amber_collect <csv_le>                            | AmBER Port Extended Information Collection For 16nm Products and Later [CSV File]         |
| --ber_limit <limit_criteria>      | --ber_limit <limit_criteria>                        | --ber_limit <limit_criteria>                        | --ber_limit <limit_criteria>                        | BER Limit Criteria [Nominal(Default)/Corner/Drift] (Optional - Default Nominal)           |
|                                   | --iteration <iteration>                             | --iteration <iteration>                             | --iteration <iteration>                             | Iteration Number of BER Collection                                                        |
| --pc                              | --pc                                                | --pc                                                | --pc                                                | Clear Counters                                                                            |
| --set_external_phy                | --set_external_phy                                  | --set_external_phy                                  | --set_external_phy                                  | Set External PHY Note: The ag is supported in NVIDIA Spectrum switch systems only.        |
|                                   | --twisted_pair_force_mode <twisted_pair_force_mode> | --twisted_pair_force_mode <twisted_pair_force_mode> | --twisted_pair_force_mode <twisted_pair_force_mode> | Twisted Pair Force Mode [MA(Master)/SL(Slave)]                                            |
| --cable                           | --cable                                             | --cable                                             | --cable                                             | Perform operations on the cables                                                          |
|                                   | --dump                                              | --dump                                              | --dump                                              | Dump cable pages in raw format                                                            |
|                                   | --ddm                                               | --ddm                                               | --ddm                                               | Get cable Digital Diagnostic Monitoring information                                       |
|                                   | --read                                              | --read                                              | --read                                              | Perform read operation from specic page                                                   |
|                                   |                                                     | --length <length>                                   | --length <length>                                   | Length of data to read in bytes (Optional - Default 1 byte)                               |
|                                   |                                                     | --page <pageNum>                                    | --page <pageNum>                                    | Specic page number to read/write                                                          |
|                                   |                                                     | --oset <oset>                                       | --oset <oset>                                       | Specic page oset to read/write                                                            |
|                                   | --write <bytes>                                     | --write <bytes>                                     | --write <bytes>                                     | Perform write operation with specic data (list of bytes, separated by ',')                |
|                                   | --prbs_select <side>                                | --prbs_select <side>                                | --prbs_select <side>                                | Module PRBS test mode side selector [MEDIA, HOST]                                         |
|                                   |                                                     | --prbs_mode <cmd>                                   | --prbs_mode <cmd>                                   | Perform PRBS test mode on the Module [EN(Enable),DS(Disable)]                             |
|                                   |                                                     |                                                     | -- generator _pattern <pattern>                     | Set PRBS generator pattern [PRBS31(default),PRBS23,PRBS7,PRBS11,PR BS9,PRBS13,SSPR,SSPRQ] |

|                      |                           | -- swap_gen erator            | Enable PAM4 MSB <-> LSB generator swapping (Optional)                                                               |
|----------------------|---------------------------|-------------------------------|---------------------------------------------------------------------------------------------------------------------|
|                      |                           | -- invert_ge nerator          | Enable PRBS generator inversion (Optional)                                                                          |
|                      |                           | -- generator _lanes <lanes>   | PRBS generator lanes to set (one or more lane separated by comma)[0,1,2,3,4,5,6,7] (Optional - Default all lanes)   |
|                      |                           | -- checker_ pattern <pattern> | Set PRBS checker pattern [PRBS31(default),PRBS23,PRBS7,PRBS11,PR BS9,PRBS13,SSPR,SSPRQ]                             |
|                      |                           | -- swap_che cker              | Enable PAM4 MSB <-> LSB checker swapping (Optional)                                                                 |
|                      |                           | -- invert_ch ecker            | Enable PRBS checker inversion (Optional)                                                                            |
|                      |                           | -- checker_l anes <lanes>     | PRBS checker lanes to set (one or more lane separated by comma)[0,1,2,3,4,5,6,7] (Optional - Default all lanes)     |
|                      |                           | -- lane_rate <rate>           | Set PRBS checker and generator lane rate [HDR(50G) (default),1.25G,SDR(2.5G),10.3125G,FDR(14G ),EDR(25G),NDR(100G)] |
|                      | -- show_diagnostic_in fo  | -- show_diagnostic_in fo      | Show PRBS diagnostic counters information                                                                           |
|                      | -- clear_diagnostic_in fo | -- clear_diagnostic_in fo     | Clear PRBS diagnostic counters                                                                                      |
| --control_parameters | --control_parameters      | --control_parameters          | Show Module Control Parameters                                                                                      |
|                      | --tx_equalization <value> | --tx_equalization <value>     | Set Module Tx Input Equalization in dB [NE(No Equalization),1,2,3,4,5,6,7,8, 9,10,11,12]                            |

|                        |                        | --rx_emphasis <value>      | Set Module RX Output Emphasis in dB. for CMIS, pre-emphasis value will be set [NE(No Equalization),0.5,1,1.5,2,2.5,3,3.5,4,5,6,7]                                                                          |
|------------------------|------------------------|----------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|                        |                        | --rx_post_emphasis <value> | Set Module Rx Post Emphasis in dB [NE(No Equalization),1,2,3,4,5,6,7]                                                                                                                                      |
|                        |                        | --rx_amplitude <value>     | Set Module Rx Output Amplitude [0(100- 400mV),1(300-600mV),2(400-800mV),3(600- 1200mV)]                                                                                                                    |
| --margin               | --margin               | --margin                   | Read the SerDes eye margins per lane                                                                                                                                                                       |
|                        | --measure_time <time>  | --measure_time <time>      | Measure time in seconds for single eye [10, 30, 60, 90, 120, 240, 480, 600 and 900] (Optional - Default 60 for PCIe and 30 for Network ports)                                                              |
|                        | --eye_select <eye_sel> | --eye_select <eye_sel>     | Eye selection for PAM4 [UP, MID, DOWN, ALL] (Default ALL)                                                                                                                                                  |
|                        | --lane <lane_index>    | --lane <lane_index>        | Run eye for specic lane index (Default all lanes)                                                                                                                                                          |
| --rx_error_injection   | --rx_error_injection   | --rx_error_injection       | Enable the RX link deterioration                                                                                                                                                                           |
|                        | --mixer_oset0 <value>  | --mixer_oset0 <value>      | Fine change to the center of the eye [0x0 to 0x7]                                                                                                                                                          |
|                        | --mixer_oset1 <value>  | --mixer_oset1 <value>      | Coarse change to the center of the eye [0x0 to 0x3]                                                                                                                                                        |
|                        | --show_mixers_oset     | --show_mixers_oset         | Show mixer oset 0 and mixer oset 1                                                                                                                                                                         |
| --rx_fec_histogram     | --rx_fec_histogram     | --rx_fec_histogram         | Provide histogram of FEC errors. The result is divided to bins. Each bin is holding dierent number of errored bit within FEC protected block                                                               |
|                        | --show_histogram       | --show_histogram           | Show FEC errors histogram                                                                                                                                                                                  |
|                        | --clear_histogram      | --clear_histogram          | Clears FEC errors histograms                                                                                                                                                                               |
| --pcie_error_injection | --pcie_error_injection | --pcie_error_injection     | Start/show PCIe error injection                                                                                                                                                                            |
|                        | --error_type <type>    | --error_type <type>        | PCIe error type [ABORT(0),BAD_DLLP_LCRC(1),BAD_TLP_LCR C(2),BAD_TLP_ECRC(3),ERR_MSG(4),MALFOR MED_TLP(5),POISONED_TLP(6),UNEXPECTE D_CPL(7),ACS_VIOLATION(8),SURPRISE_LINK _DOWN(100),RECEIVER_ERROR(101)] |

|       | --error_duration <duration>   | Error duration, depend on the error type                                           |
|-------|-------------------------------|------------------------------------------------------------------------------------|
|       | --injection_delay <delay>     | Delay in micro-seconds before applying the error (Optional)                        |
|       | --error_parameters <params>   | Comma-separated parameters for selected error type (param0,param1,param2,param3)   |
|       | --dbdf <dbdf>                 | Destination bus device function, e.g af:00.0 (Optional used for specic error type) |
| --yes | --yes                         | Non-interactive mode, answer yes to all questions                                  |

Examples:

Get info of &lt;device&gt;, &lt;port\_number&gt;:

```
mlxlink -d <device> -p <port_number>
```

Get info of &lt;device&gt;, &lt;port\_number&gt; and BER Counters:

```
mlxlink -d <device> -p <port_number> -c
```

Get info of &lt;device&gt;, &lt;port\_number&gt; and Transmitter Parameters:

```
mlxlink -d <device> -p <port_number> --show_serdes_tx
```

Congure Port State:

```
mlxlink -d <device> -p <port_number> --port_state UP
```

Congure Port Speeds:

mlxlink -d &lt;device&gt; -p &lt;port\_number&gt; --speeds 25G,50G,100G

Congure FEC:

```
mlxlink -d <device> -p <port_number> --fec RS
```

Congure Port for Physical Test Mode:

```
mlxlink -d <device> -p <port_number> --test_mode EN (--rx_prbs PRBS31 --rx_rate 25G --tx_prbs PRBS7 --tx_rate 10G --invert_rx_polarity --invert_tx_polarity)
```

Perform PRBS Tuning:

```
mlxlink -d <device> -p <port_number> --test_mode TU
```

## Note

RX and TX lane rates for new devices include the PAM4 speeds (50G\_1X and 100G\_2X).

```
eg:
```

```
mlxlink -d <device> --test_mode EN --rx_rate [normal speeds | 50G_1X | 100G_2X] --tx_rate [normal speeds | 50G_1X | 100G_2X]
```

## Note

The PRBS pattern congured in PAM4 rates is PRBSQ.

Cable operations:

mlxlink -d &lt;device&gt; --cable [Options]

Dump cable EEPROM pages:

mlxlink -d &lt;device&gt; --cable --dump

Get cable DDM information:

mlxlink -d &lt;device&gt; --cable --ddm

Read from cable:

mlxlink -d &lt;device&gt; --cable --read --page &lt;page number&gt; --offset &lt;bytes offset&gt; --length &lt;number of bytes&gt;

Write to cable:

```
mlxlink -d <device> --cable --write <bytes separated by comma> --
```

page &lt;page number&gt; --offset &lt;bytes offset&gt;

Congure Transmitter Parameters (on lane, to database):

```
mlxlink -d <device> -p <port_number> --serdes_tx <polar- ity>, <ob_tap0>,<ob_tap1>,<ob_tap2>,<ob_bias>,<ob_preemp_mode>, <ob_reg>,<ob_leva> (--serdes_tx_lane <lane number>) (--database)
```

Congure Transmitter Parameters for 16nm devices:

```
mlxlink -d <device> -p <port_number> --serdes_tx <pre_2_tap>, <pre_tap>,<main_tap>,<post_tap>,<ob_m2lp>,<ob_amp>
```

Getting PCIe links info:

```
mlxlink -d /dev/mst/mt41682_pciconf0 --port_type PCIE --show_links Valid PCIe Links ----------------: depth, pcie_index, node, port Link 1 : 3 , 0 , 0 , 60 Link 2 : 3 , 0 , 1 , 61 Link 3 : 3 , 0 , 2 , 62 ..
```

To query information for a specic link, the depth, pcie\_index and node for the link must be specied:

```
mlxlink -d /dev/mst/mt41682_pciconf0 --port_type PCIE --depth 3 --pcie_index 0 --node 1 --show_serdes_tx --show_eye   PCIe Operational (Enabled) Info -------------------------------Depth, pcie index, node : 3 , 0 , 1
```

```
Link Speed Active (Enabled) : 8G-Gen 3 (16G-Gen 4 ) Link Width Active (Enabled) : 2X (16X) EYE Opening Info (PCIe) -----------------------Physical Grade : 84 , 84 Height Eye Opening [mV] : 1194 , 1194 Phase Eye Opening [psec] : 84 , 84 Serdes Tuning Transmitter Info (PCIe) -------------------------------------Serdes TX parameters            : Pol ,tap0 ,tap1 ,tap2 ,bias ,preemp_mode ,reg ,leva Lane 0 : 0 , 21 , 92 , 7 , 15 , 1 , 10 , 9 Lane 1 : 1 , 21 , 92 , 7 , 15 , 1 , 10 , 9 Lane 2 : 0 , 21 , 92 , 7 , 15 , 1 , 10 , 9 Lane 3 : 1 , 21 , 92 , 7 , 15 , 1 , 10 , 9 Lane 4 : 0 , 21 , 92 , 7 , 15 , 1 , 10 , 9 Lane 5 : 1 , 21 , 92 , 7 , 15 , 1 , 10 , 9 Lane 6 : 0 , 21 , 92 , 7 , 15 , 1 , 10 , 9 Lane 7 : 1 , 21 , 92 , 7 , 15 , 1 , 10 , 9
```

To print the output in JSON format:

```
mlxlink -d <device> --show_module --json
```

To show ports group map (for NVIDIA Quantum and NVIDIA Spectrum-2):

mlxlink -d&lt;device&gt; --show\_tx\_group\_map 0

To assign ports to a specic group on NVIDIA Quantum and NVIDIA Spectrum-2:

```
mlxlink -d <device> --tx_group_map 1 -ports 1 , 2 , 3 , 5 , 4 , 8 , 7 , 8 , 9 , 10 ,
```

To show histogram of FEC errors:

```
mlxlink -d /dev/mst/mt4125_pciconf0 --rx_fec_histogram --
```

show\_histogram

To clear histogram:

mlxlink -d /dev/mst/mt4125\_pciconf0 --rx\_fec\_histogram --clear\_histogram

## Margin Scan Tool

The margin scan tool is used for scanning PCIe or Network ports (in EDR\25G or HDR\PAM4 speeds).

## Note

If the margin scan fails with an "eye scan not completed" message, perform a reboot and run the scan again.

```
11
```

To enable the margin scan with a measure time of 10 seconds:

```
mlxlink -d <device> --port_type PCIE -margin -measure_time 10
```

To enable the margin scan for Multi-host or Socket Direct systems through:

- depth, pcie\_index and node:
- The local port (can be shown by the -show\_links command):

```
mlxlink -d <device> --port_type PCIE -depth 0 -pcie_index 1 -node 0 -margin -measure_time 30
```

```
mlxlink -d <device> --port_type PCIE -port 1 -margin -measure_time 10
```

## RX Error Injection

Allows modifying the Eye Center capability by changing the mixer\_oset0 (ne change) and mixer\_oset1 (coarse change) ags for 28nm products to produce RX errors.

## Flags Usage

- To change the mixers values:
- Note

```
mlxlink -d /dev/mst/mt4117_pciconf0 --rx_error_injection --mixer_offset0 0x200 --mixer_offset1 0x305
```

Modifying mixer\_offset0 and mixer\_offset1 ags can change the Eye Center and might cause link degradation.

- To query the mixers values:

```
mlxlink -d /dev/mst/mt4117_pciconf0 --rx_erro r_injection --show_mixers_offset
```

## Module PRBS Test Mode

The module PRBS test mode can be performed by using the new ags under the --cable command.

## Note

- This feature supports Active/Optical CMIS modules only.
- Either the media or host side can run with PRBS mode.
- To enable the PRBS test mode, the module should be plugged in and active.

## Enabling\Disabling The Module PRBS Test Mode

To enable the module PRBS test mode, the side of the module should be selected using the --prbs\_select ag. After providing the --cable ag, either the HOST or the MEDIA side should be selected, so the --prbs\_mode &lt;EN\DS&gt; can be used to enable or disable the PRBS test mode process.

For example, the following command will enable the PRBS test mode on the HOST side of the module:

```
mlxlink -d /dev/mst/mt53104_pciconf0 --port 3 --cable --prbs_select HOST --prbs_mode EN
```

The command above will put the HOST side of the module in PRBS test mode with default Checker and Generator parameters.

The Checker and Generator parameters can be overridden while enabling the PRBS test mode according to their related ags in the help menu:

```
mlxlink -d /dev/mst/mt53104_pciconf0 --port 3 --cable --prbs_select HOST --prbs_mode EN --checker_pattern PRBS13 --invert_checker --generator_pattern PRBS31 --swap_generator --lane_rate HDR
```

To disable the PRBS test mode, the following command can be executed:

```
mlxlink -d /dev/mst/mt53104_pciconf0 --port 3 --cable --prbs_select HOST --prbs_mode DS
```

## Getting Module Information

Some of the module information can be presented using the --show\_module ag.

For example, the following command will present the module information for the module connected to port 1 on the switch:

```
mlxlink -d /dev/mst/mt53120_pci_cr0 --port 1 --show_module Module Info -----------
```

```
Identifier                         : OSFP Compliance                         : IB HDR,200GBASE-SR4 Cable Technology                   : 850 nm VCSEL Cable Type                         : Optical Module (separated) OUI                                : Nvidia Vendor Name                        : NVIDIA Vendor Part Number                 : MMA4U00-HS Vendor Serial Number               : MT2134FT06348 Rev                                : A3 Wavelength [nm]                    : 850 Transfer Distance [m]              : 10 Attenuation (5g,7g,12g,25g,53g)[dB]: N/A FW Version                         : 40.55 . 0 Digital Diagnostic Monitoring      : Yes Power Class                        : 12.0 W max CDR RX                             : ON,ON,ON,ON,ON,ON,ON,ON CDR TX                             : ON,ON,ON,ON,ON,ON,ON,ON LOS Alarm                          : N/A Temperature [C]                    : 36 [-10 .. 80 ] Voltage [mV]                       : 3280 [ 3100 .. 3500 ] Bias Current [mA]                  : 7.460 , 7.490 , 7.292 , 7.348 , 7.430 , 7.200 , 7.392 , 7.300 [ 5.492 .. 8.5 ] Rx Power Current [dBm]             : 40 ,-40 ,-40 ,-40 ,-40 ,-40 ,-40 ,-40 [-13.372 .. 5.4 ] Tx Power Current [dBm]             : 0.473 , 0.477 , 0.282 , 0.434 , 0.766 , 0.645 , 0.500 , 0.500 [-11.427 .. 5.4 ] Intra-ASIC Latency [ns]            : N/A Module Datapath Latency [ns]       : N/A Round Trip Latency [ns]            : N/A SNR Media Lanes [dB]               : N/A SNR Host Lanes [dB]                : N/A IB Cable Width                     : N/A Memory Map Revision                : 64 Linear Direct Drive                : 0 Cable Breakout                     : Unspecified SMF Length                         : N/A
```

```
MAX Power                          : 48 Cable Rx AMP                       : 1 Cable Rx Emphasis (Pre)            : 0 Cable Rx Post Emphasis             : 0 Cable Tx Equalization              : 0 Wavelength Tolerance               : 15 .0nm Module State                       : Ready state DataPath state [per lane]          : DPActivated,DPActivated,DPActivated,DPActivated,DPActivated,DPActiv Rx Output Valid [per lane]         : 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 Nominal bit rate                   : N/A Rx Power Type                      : Average power Manufacturing Date                 : 24_08_21 Active Set Host Compliance Code    : IB HDR Active Set Media Compliance Code   : 200GBASE-SR4 Error Code Response                : ConfigUndefined Module FW Fault                    : 0 DataPath FW Fault                  : 0 Tx Fault [per lane]                : 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 Tx LOS [per lane]                  : 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 Tx CDR LOL [per lane]              : 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 Rx LOS [per lane]                  : 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 Rx CDR LOL [per lane]              : 1 , 1 , 1 , 1 , 1 , 1 , 1 , 1 Tx Adaptive EQ Fault [per lane]    : 0 , 0 , 0 , 0 , 0 , 0 , 0 , 0 mlxlink -d /dev/mst/mt53104_pciconf0 --port 3 --cable --prbs_select HOST --clear_diagnostic_info
```

## PRBS Diagnostic Counters Information

After performing the PRBS test mode, the module counters can be queried by using the following command:

```
mlxlink -d /dev/mst/mt53104_pciconf0 --port 3 prbs_select HOST --show_diagnostic_info
```

```
--cable --
```

The module PRBS test mode counters can be cleared by using the following command, which will clear the diagnostic counters on the HOST side only:

```
mlxlink -d /dev/mst/mt53104_pciconf0 --port 3 --cable --prbs_select HOST --clear_diagnostic_info
```

## Module Control Parameters

Some of the module parameters can be controlled by mlxlink after providing the --control\_paramenter ag, which can be executed under the --cable ag.

The possible parameters can be controlled as follows:

- Reading and conguring Tx Equalization
- Reading and conguring Rx Emphasis (PreCursor &amp; PostCursor)
- Reading and conguring Rx Amplitude

## Note

- To apply the changes, the link should be disabled rst.
- After conguring a new parameter, the link should be raised again to allow the rmware to load the new conguration.
- Cable control parameters are valid for active\optical modules only.

## Querying and Conguring The Module Control Parameters

To query the currently congured module control parameters, the

--control\_parameters ag can be used under the --cable ag as follows:

```
mlxlink -d /dev/mst/mt53104_pciconf0 --cable --control_parameters ... Module Control Parameters -------------------------TX Equalization                 : 1dB RX Emphasis (pre)               : 2 .5dB RX Post Emphasis                : No Equalization RX Amplitude                    : 600 -1200 mV (P-P)
```

To congure the module control parameters, the following command can be executed:

```
mlxlink -d /dev/mst/mt53104_pciconf0 --cable --control_parameters --tx_equalization 2 --rx_amplitude 1
```

## Tool Usage with NIC vs. Switch (-p Flag)

When using the mlxlink tool with an adapter card, notice that the "label\_port" -p ag should not be used. To address dierent ports, please use dierent MST devices.

For example:

To address port 1 when using ConnectX-4:

```
mlxlink -d /dev/mst/mt4115_pciconf0
```

To address port 2, use:

mlxlink -d /dev/mst/mt4115\_pciconf0. 1

<!-- image -->

## Note

- Any mlxlink command for a switch should include the " to address the specic port in the switch.
- When working with an adapter card, if an MTUSB is used for communication with the NVIDIA NIC, to address port 2, use

<!-- image -->

```
mlxlink -d /dev/mst/mt4115_pciconf0 --gvmi_address <0xAddress> .
```

## Tool Usage on NVIDIA Quantum HDR Switch Systems with Split Ports

If the split port number is not provided by the ibdiagnet tool, to use mlxlink on NVIDIA Quantum HDR based switch systems split ports, run:

```
mlxlink -d lid-<LID> -p <formula>
```

Formula:

In case of 2X port:

- 1- port\_num = round\_down[(Iblinkinfo\_port\_num + 1)*0.5]
- 2- if (Iblinkinfo\_port\_num + 1) modulo 2 =1 then append '/2' to port\_num

In case of 4X port, use only item #1 above.

Example:

```
43 23 [ ] ==( 2X 53.125 Gbps Active/ LinkUp)==> mlxlink -d lid43 -p 12 43 24 [ ] ==( 2X 53.125 Gbps Active/ LinkUp)==> mlxlink -d lid43 -p 12 / 2
```

## Tool Usage on NVIDIA Quantum-2 NDR Switch Systems

In NVIDIA Quantum-2 NDR switch systems, there are 32-OSFP cages (8x), where each one holds 2 (4x) ports instead of 1, and each port can be accessed by providing the cage number and the port in the cage - 'Cage/Port'.

```
mlxlink -d <mst deivce> -p <Cage>/<Port>
```

If the split prole is ready, it is possible to access the split ports by providing the number of split to the port ag, e.g.:

- To access the main port of 15/2:
- To access the split port of 15/2:

```
mlxlink -d <mst deivce> -p 15 / 2
```

```
mlxlink -d <mst deivce> -p 15 / 2 / 2
```

## PCIe

## Link Speed and Width

For PCIe link speed and width, use the following ag: --port\_type PCIE .

```
PCIe Operational (Enabled) Info -------------------------------Depth, pcie index, node     : [Depth, pcie index, node] Link Speed Active (Enabled) : [Freq - Gen] Link Width Active (Enabled) : [Width]
```

## PCIe Switch

When using NVIDIA ConnectX-5 and newer devices, the PCIe interface can be congured for a PCIe switch. When the PCIe switch is enabled, the depth, pcie\_index and node parameters are needed in order to specify the PCIe port from which the requested information (such as counters or eye info) is gathered.

| Par am eter s   | Description                                                                                                                                                                                                                                                                                                                       |
|-----------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Dep th          | This parameter denes the number of layers from the Root Complex to the specic port. For NVIDIA ConnectX adapter cards multi-host mode, the depth should be set to 0. For NVIDIA BlueField/BlueField-2 JBoF, the depth should be set to 3.                                                                                         |
| Pcie _ind ex    | This parameter denes the root complex ID or host index. For NVIDIA ConnectX adapter cards multi-host mode, the pcie_index is the host index (0-3). For NVIDIA BlueField/BlueField-2 JBoF, the pcie_index is always 0.                                                                                                             |
| Nod e           | This parameter denes the specic PCIe port. For NVIDIA ConnectX adapter cards multi-host mode, the node is always 0 for each host_index. For NVIDIA BlueField JBoF mode, this parameter range is 0x0-0xF, which amounts for up to 16 possible ports for BlueField JBoF. For NVIDIA BlueField-2, this parameter's range is 0x0-0x7. |

| Par am eter s   | Description                                                                                                                                                                                                                                                                                                                 |
|-----------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|                 | Note: For NVIDIA BlueField/BlueField-2 SmartNIC mode, the PCIe link information can only be gathered from the external host. The PCIe interface status cannot be retrieved from the Arm side. When retrieving the PCIe link information from the external host, there is no need to specify the depth, pcie_index and node. |

## Example: NVIDIA BlueField JBoF Mode

```
# mlxlink -d /dev/mst/mt41682_pciconf0 --port_type pcie --depth 3 --pcie_index 0 --node 4 -c PCIe Operational (Enabled) Info -------------------------------Depth, pcie index, node         : 3 , 0 , 4 Link Speed Active (Enabled)     : 8G-Gen 3 (16G-Gen 4 ) Link Width Active (Enabled)     : 2X (2X) Management PCIe Timers Counters Info ------------------------------------dl down                         : 0 Management PCIe Performance Counters Info -----------------------------------------RX Errors                       : 0 TX Errors                       : 0 CRC Error dllp                  : 0 CRC Error tlp                   : 0
```

## Link Counters

For PCIe counters information, use the

--port\_type PCIE -c ag.

```
Management PCIe Timers Counters Info ------------------------------------dl down                         : [link down counter] Management PCIe Performance Counters Info -----------------------------------------RX Errors                       : [Rx Errors] TX Errors                       : [Tx Errors] CRC Error dllp                  : [CRC Errors dllp] CRC Error tlp                   : [CRC Errors tlp]
```

- RX Errors: indicate the number of transitions to recovery required due to framing errors and CRC (dlp and tlp) errors.
- TX Errors: indicate the number of transitions to recovery required due to EIEOS and TS errors.
- CRC Error dllp: indicate CRC error in Data Link Layer Packets.
- CRC Error tlp: indicate CRC error in Transaction Layer Packet.

## Example:

```
# mlxlink -d /dev/mst/mt4123_pciconf0 --port_type PCIE -c PCIe Operational (Enabled) Info -------------------------------Depth, pcie index, node         : 0 , 0 , 0 Link Speed Active (Enabled)     : 16G-Gen 4 (16G-Gen 4 ) Link Width Active (Enabled)     : 16X (16X) Management PCIe Timers Counters Info ------------------------------------
```

```
dl down                         : 3 Management PCIe Performance Counters Info -----------------------------------------RX Errors                       : 0 TX Errors                       : 16 CRC Error dllp                  : 0 CRC Error tlp                   : 0
```

## Link Eye Opening and Grade

For PCIe link physical grade and eye opening information, use the --port\_type PCIE -e ag.

```
EYE Opening Info (PCIE) ------------------------Physical Grade : [Grade0, Grade1, Grade2, Grade3, Grade4, Grade5, Grade6, Grade7, Grade8, Grade9, Grade10, Grade11, Grade12, Grade13, Grade14, Grade15] Height Eye Opening [mV] : [Height0, Height1, Height2, Height3, Height4, Height5, Height6, Height7, Height8, Height9, Height10, Height11, Height12, Height13, Height14, Height15] Phase Eye Opening [psec] : [Phase0, Phase1, Phase2, Phase3, Phase4, Phase5, Phase6, Phase7, Phase8, Phase9, Phase10, Phase11, Phase12, Phase13, Phase14, Phase15]
```

## Example:

```
# mlxlink -d /dev/mst/mt4123_pciconf0 --port_type PCIE -e PCIe Operational (Enabled) Info -------------------------------
```

```
Depth, pcie index, node         : 0 , 0 , 0 Link Speed Active (Enabled)     : 16G-Gen 4 (16G-Gen 4 ) Link Width Active (Enabled)     : 16X (16X) EYE Opening Info (PCIe) -----------------------Physical Grade                  : 57279 , 56340 , 59340 , 61824 , 55140 , 60501 , 61530 , 57392 , 61573 , 58930 , 62752 , 60421 , 57188 , 59796 , 60066 , 60847 Height Eye Opening [mV]         : 292 , 288 , 314 , 325 , 278 , 310 , 319 , 299 , 316 , 318 , 343 , 323 , 310 , 311 , 335 , 318 Phase  Eye Opening [psec]       : 30 , 30 , 30 , 30 , 30 , 30 , 30 , 30 , 30 , 28 , 28 , 28 , 28 , 30 , 28 , 30
```

## Pass/Fail Criteria

## SLRED (ConnectX-6/ConnectX-6 Dx/ConnectX-6 Lx)

```
mlxlink -d [device] --port_type PCIE --margin
```

## Gen3

| Gen3                   | Gen3                  |
|------------------------|-----------------------|
| Eye Grade              | Figure of Merit (FOM) |
| 0 < Eye Grade < 700    | FAIL                  |
| 700 < Eye Grade < 2300 | Gray area             |
| 2300 < Eye Grade       | PASS                  |

## Gen4

| Gen4                  | Gen4      |
|-----------------------|-----------|
| Eye Margin            | FOM       |
| 0 < Eye Grade < 150   | FAIL      |
| 150 < Eye Grade < 400 | Gray area |
| 400 < Eye Grade       | PASS      |

## PCIE Error Injection

This test feature allows errors injection over the PCI links. It is used to verify that the system can handle the PCIe errors, which rarely occur in regular usage.

The ConnectX-7 device includes testability features that can be congured to act as an error injection 'exerciser' in order to test other components in the system. This is supported when the ConnectX-7 is used as a PCIe switch.

## Note

- This is a PCIe related feature that should be run over PCIe links only ( --port\_type PCIE ) with specic depth, PCIe index and node (DPN).
- If the DPN is not provided, the tool will take the default values 0,0 and 0, respectively.
- The mapping between the BDF and its DPN can be found by executing the show\_links command (see example below).

## Error Types

| ID   | Error Type   | Description   | Unit   | Additional Parameter s   | Advanced Error Reporting Flag Set   |
|------|--------------|---------------|--------|--------------------------|-------------------------------------|

|    |                |                                                                                                                                                                                          |          | ( -- errors_ paramet ers )                                        | by This Error                                                                        |
|----|----------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|-------------------------------------------------------------------|--------------------------------------------------------------------------------------|
|  0 | ABORT          | Cancels the current pending error, if exists.                                                                                                                                            | NA       | NA                                                                | NA                                                                                   |
|  1 | BAD_DLLP_LC RC | Flips a bit in the LCRC of the next ' error_duration ' DLLPs that are transmitted through the port.                                                                                      | Packet s | NA                                                                | Bad DLLP Status                                                                      |
|  2 | BAD_TLP_LCR C  | Flips a bit in the LCRC of the next ' error_duration ' TLPs that are transmitted through the port. The packets are VDM TLPs that are sent by the port to the destination BDF - ' dbdf '. | Packet s | NA                                                                | Bad TLP Status                                                                       |
|  3 | BAD_TLP_ECR C  | Flips a bit in the ECRC of the next ' error_duration ' TLPs that are transmitted through the port. The packets are VDM TLPs that are sent by the port to the destination BDF - ' dbdf '. | Packet s | NA                                                                | ECRC Error Status                                                                    |
|  4 | ERR_MSG        | Sends an error signaling message to the RC.                                                                                                                                              | Packet s | Parameter 0: message type 0 - Correctabl e 1 - Nonfatal 2 - Fatal | ERR_COR Received / Non-Fatal Error Messages Received / Fatal Error Messages Received |
|  5 | MALFORMED_ TLP | Sends an ' error_duration ' PM_ACTIVE_STATE_NACK message to the destination BDF - ' dbdf ' with TC=1 instead of 0.                                                                       | Packet s | NA                                                                | Malforme d TLP Status                                                                |

| 6    | POISONED_TL P       | Sends an ' error_duration ' VDMs with data to the destination BDF - ' dbdf ' with EP = 1.                                                                              | Packet s   | NA   | Poisoned TLP Received          |
|------|---------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|------|--------------------------------|
| 7    | UNEXPECTED_ CPL     | Sends ' error_duration ' completions to the destination BDF - ' dbdf ' with 0x tag.                                                                                    | Packet s   | NA   | Unexpect ed Completio n Status |
| 8    | ACS_VIOLATIO N      | Sends ' error_duration ' VDMs to the destination BDF - ' dbdf ' with source_bdf=0.                                                                                     | Packet s   | NA   | ACS Violation Status           |
| 10 0 | SURPRISE_LIN K_DOWN | Sets a port state to DETECT.                                                                                                                                           | NA         | NA   | Surprise Down Error Status     |
| 10 1 | RECEIVER_ERR OR     | Sends a clock instead of data for ' error_duration ' usecs. A value of 0 in ' error_duration' means that this error must be toggled by the rmware as fast as possible. | uSec       | NA   | Receiver Error Status          |

## PCIe Error Injection Inputs

The following values should be provided in the error injection command line. Some values may be optional according to the error type.

| Input          | Comman d Line Flag   | Description                                                                                                                            | Obli gato ry   | Def ault   |
|----------------|----------------------|----------------------------------------------------------------------------------------------------------------------------------------|----------------|------------|
| Error Type     | -- error_ type       | Error type according to the table above.                                                                                               | Yes            | -          |
| Error Duration | -- durati on         | The minimal number of packets with this error that will be sent, or the minimal amount of time that this error state would be applied. | No             | 1          |

| Injection Delay         | -- inject ion_de lay   | Delay in microseconds before the error is applied. This allows time for the completion to return to the tool caller correctly. A higher value can be used to allow the system to get to a lower power state.   | No   | 0       |
|-------------------------|------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------|---------|
| Destinati on BDF        | --dbdf                 | Destination BDF. Relevant for some of the errors that require packet generation. See error table above.                                                                                                        | No   | 0:0 0.0 |
| Addition al Paramet ers | -- errors _param eters | Additional parameters according to the error type. See error table above.                                                                                                                                      | No   | 0       |

Mlxlink will trigger the rmware to start the error injection process by providing the --pcie\_error\_injection ag with the requested conguration parameters.

Note that the command returns immediately, but the error injection can take longer to complete (according to the error duration and injection delay inputs).

When the tool is run without the parameters above, it will query the error injection state Whether it is ready to start a new error injection, or it is in the middle of the previous injection.

## Usage Example

Start the process by performing error injection with error type UNEXPECTED\_CPL.

This example shows how to start the error injection by sending 5 unexpected completion packets. The packets (of error type UNEXPECTED\_CPL (id 7)) are directed from BDF 05:00.0 to BDF 06:0.0 after 500 µ s of sending the command in the following environment:

| PCIe Component                          | BDF     |
|-----------------------------------------|---------|
| Root port                               | 00:01.0 |
| (exerciser) PCIe Switch Upstream port   | 01:00.0 |
| (exerciser) PCIe Switch Downstream port | 05:00.0 |
| Endpoint                                | 06:00.0 |

To get the related depth, pcie\_index and node for the specic BDF 05:00.0, the show\_links command should be executed as follows:

```
mlxlink -d /dev/mst/mt4129_pciconf0 --port_type PCIE --show_links Valid PCIe Links ----------------Legend                          : depth ,pcie_index ,node ,port ,bdf Link 1                          : 0     ,0          ,0    ,0 ,01:00.0 Link 2                          : 3     ,0          ,0    ,60 ,05:00.0
```

In this case, the depth, pcie\_index, and node ags for the downstream port should be 3, 0, and 0, respectively.

Then, the following command can be executed to start the process:

```
mlxlink -d /dev/mst/mt4129_pciconf0 --port_type PCIE --depth 3 --pcie_index 0 --node 0 --pcie_error_injection --error_type UNEXPECTED_CPL --error_duration 5 --dbdf 06:00.0 --injection_delay 500 PCIe Operational (Enabled) Info -------------------------------Depth, pcie index, node         : 3, 0, 0 Link Speed Active (Enabled)     : 16G-Gen 4 (16G-Gen 4) Link Width Active (Enabled)     : 16X (16X) PCIe error injection might cause a PCIe bus failures or a system hang Do you want to continue ? yes Starting PCIe Error Injection...
```

## Query Error Injection Status

After sending the conguration command, the progress of the process can be checked by executing the tool with the pcie\_error\_injection ag only:

```
mlxlink -d /dev/mst/mt4129_pciconf0 --port_type PCIE --depth 3 --pcie_index 0 --node 0 --pcie_error_injection PCIe Operational (Enabled) Info -------------------------------Depth, pcie index, node         : 3, 0, 0 Link Speed Active (Enabled)     : 16G-Gen 4 (16G-Gen 4) Link Width Active (Enabled)     : 16X (16X) PCIe Error Injection Info -------------------------Error Injection Status : In progress Error Injection Type : UNEXPECTED_CPL Error Injection Duration : 5 Packets
```

Once the process is complete, the output will be changed to "ready". This means that another error injection request can be submitted:

```
mlxlink -d /dev/mst/mt4129_pciconf0 --port_type PCIE --depth 3 --pcie_index 0 --node 0 --pcie_error_injection PCIe Operational (Enabled) Info -------------------------------Depth, pcie index, node         : 3, 0, 0 Link Speed Active (Enabled)     : 16G-Gen 4 (16G-Gen 4) Link Width Active (Enabled)     : 16X (16X) PCIe Error Injection Info -------------------------
```

Error Injection Status Error Injection Type

: Ready

: N/A

Error Injection Duration

: N/A

## mlxfwstress Utility

<!-- image -->

## Note

The tool can support new devices only once the tool is upgraded to its latest version.

mlxfwstress enables/disables various rmware stress ows. It can work in multiple modes:

- Enable/disable a specic set of stress types
- Clear all stress types
- Random mode:
- Single mode - choose one stress type in each iteration and enable/disable it
- Wild-mode- choose multiple stress types in each iteration and enable/disable them

Each time a stress type is chosen in a random iteration, the opposite operation is done on it (e.g., if a stress type is turned on, in the next iteration it will be turned o and vice versa).

- Toggle mode:
- Turns on and o the list of stress types alternating. Can be used with iterations.

## Note

To disable a stressor while in toggling mode, rst you must disable the mlxfwstress tool, and only after that disable the stressor.

- Clear semaphore:

Note: This functionality is supported in ConnectX-3 Pro adapter cards only.

## mlxfwstress Synopsis

```
# mlxfwstress [-d|--dev <DeviceName>] [-h|--help] [-v|--version] stress-type <Stress type>] [--iterations <Iterations>] [--stressdelay <Stress delay>] [--max-rand-on <Max rand on>] [--hang-type
```

```
[-o|--operation <Operation>] [--rand-mode <Random mode>] [-t|-<Hang type>] [--seed <seed>] [--toggle-time <x,y>]
```

## where:

| -d&#124;--dev <DeviceName>          | Perform operation for a specied device                                 |
|-------------------------------------|------------------------------------------------------------------------|
| -h&#124;--help                      | Show this message and exit                                             |
| -v&#124;--version                   | Show the executable version and exit                                   |
| -o&#124;--operation <Operation>     | Choose operation: on, o, clear_all, random query, clear_semaphore      |
| --rand-mode <Random mode>           | Choose a random mode: single, wild                                     |
| -t&#124;--stress-type <Stress type> | Specify a list of stress types separated by comma. (See Stress Types.) |
| --iterations <Iterations>           | Specify the number of iterations.                                      |

| --stress-delay <Stress delay>   | Specify the stress delay in seconds (can be oat). Note: Some stress ows may take more time. Recommended values: 0-1    |
|---------------------------------|------------------------------------------------------------------------------------------------------------------------|
| --max-rand-on <Max rand on>     | Specify the maximal time a stress is allowed to be on in random mode in seconds. Recommended values (0,1] Default is 1 |
| --hang-type <Hang type>         | Specify a list of hang types separated by comma. (See Hang Types.)                                                     |
| --seed <seed>                   | Specify the seed for the random.                                                                                       |
| --toggle-time <x,y>             | Toggle time after o, both in seconds (can be oat). If y is not supplied the tool will use equal values for x and y     |

## Stress Types

## ConnectX-4/ConnectX-4 Lx/ConnectX-5 Adapter Cards Stress Types

The following are the stress types available for ConnectX-4/ConnectX-4 Lx/ConnectX-5 adapter cards:

| Category     | Stress Type                     | Description                                               | Notes   |
|--------------|---------------------------------|-----------------------------------------------------------|---------|
| Transpar ent | PAUSE_STORM_GENERATIO N         | Generates pause frames from the device toward the network |         |
| Transpar ent | INVALIDATE_INTERNAL_CAC HE_RX_1 | Invalidates STE cache                                     |         |
| Transpar ent | INVALIDATE_INTERNAL_CAC HE_RX_2 | Invalidates qp L0 cache (RX)                              |         |
| Transpar ent | INVALIDATE_INTERNAL_CAC HE_RX_3 | Invalidates dct L0 cache (RX)                             |         |
| Transpar ent | INVALIDATE_INTERNAL_CAC HE_RX_4 | Invalidates scatter list cache in RX                      |         |
| Transpar ent | INVALIDATE_INTERNAL_CAC HE_CQ   | Invalidates CQC cache                                     |         |

| Category   | Stress Type                          | Description                          | Notes                                                                                                            |
|------------|--------------------------------------|--------------------------------------|------------------------------------------------------------------------------------------------------------------|
|            | INVALIDATE_INTERNAL_CAC HE_SX1       | Invalidates SXDC cache               |                                                                                                                  |
|            | INVALIDATE_INTERNAL_CAC HE_RX_5      | Invalidates LDB cache                |                                                                                                                  |
|            | INVALIDATE_INTERNAL_CAC HE_GENERAL_1 | Invalidates RO caches                |                                                                                                                  |
|            | INVALIDATE_INTERNAL_CAC HE_SX2       | Invalidates pkey cache (SX)          |                                                                                                                  |
|            | INVALIDATE_INTERNAL_CAC HE_SX3       | Invalidates guid cache (SX)          |                                                                                                                  |
|            | INVALIDATE_INTERNAL_CAC HE_QP        | Invalidates QPC (main QP cache unit) |                                                                                                                  |
| Hang FW/HW | PACKET_DROP                          | Drops N packets on portx             | This type requires the following extra ags: num_of_pack ets - 8 bit (max 15) port_num - 8 bit (should be 1 or 2) |

## ConnectX-3 Pro Adapter Cards Stress Types

The following are the stress types available for ConnectX-3 Pro adapter cards:

<!-- image -->

## Note

Stressors in "Transparent" category that are active for more than 100 msec, may cause resiliency.

| Categor y    | Stress Type                                                                                         | Description                                                                                   |
|--------------|-----------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------|
| Transpa rent | STOP_CE_INSTAGE _EQE                                                                                | Stops sending EQEs created by the hardware (not the ones created by the rmware).              |
| Transpa rent | STOP_EDBH                                                                                           | Stops the handling of external doorbells.                                                     |
| Transpa rent | STOP_IDBH                                                                                           | Stops the handling of internal doorbells.                                                     |
| Transpa rent | STOP_QPC_MISS_ MACHINE_0 STOP_QPC_MISS_ MACHINE_1 STOP_QPC_MISS_ MACHINE_2 STOP_QPC_MISS_ MACHINE_3 | Spots reading a QPC from the ICM on a miss-blocking hardware/rmware that accesses the QPC     |
| Transpa rent | LOCK_CEGW                                                                                           | Locks the CQE gateway.                                                                        |
| Transpa rent | LOCK_OBGW_TPT LOCK_OBGW_TCU LOCK_OBGW_SXD                                                           | Locks the OBGW (access to the host memory gateway).                                           |
| Transpa rent | LOCK_QPCGW_RX                                                                                       | Locks QPCGW.                                                                                  |
| Transpa rent | LOCK_SEMAPHOR E_IPC_RX0 LOCK_SEMAPHOR E_IPC_RX1 LOCK_SEMAPHOR E_IPC_LDB LOCK_SEMAPHOR E_IPC_SX1     | Locks the IPC semaphore.                                                                      |
| Transpa rent | INVALIDATE_CACH ES                                                                                  | Invalidates caches.                                                                           |
| Perform ance | STOP_SXP_VL_AR B_PORT1 STOP_SXP_VL_AR B_PORT2                                                       | Stops transmission of packets to the wire. Causes head- of-line packet drop (HLL) if enabled. |
| Perform ance | RX_BACKPRESSU RE                                                                                    | Stops the RX pipe - back-pressure to wire- sending tx pauses.                                 |
| Perform ance | DROP_PACKETS_T X                                                                                    | Drops packets on the TX side.                                                                 |

## Turning On Stress Types

To turn on a specic stress type:

mlxfwstress -d mt4103\_pciconf0 -o on -t STOP\_CE\_INSTAGE\_EQE

-------------------------------------------------

Operation: [ON]

-------------------------------------------------

Turning ON stress type: stop\_ce\_instage\_eqe -PASSED

To turn on a set of stress types:

mlxfwstress -d mt4103\_pciconf0 -o on -t STOP\_CE\_INSTAGE\_EQE,STOP\_QPC\_MISS\_MACHINE\_3,LOCK\_SEMAPHORE\_IPC\_RX1

-------------------------------------------------

Operation: [ON]

-------------------------------------------------

Turning ON stress type: stop\_ce\_instage\_eqe -PASSED

Turning ON stress type: stop\_qpc\_miss\_machine\_3 -PASSED

Turning ON stress type: lock\_semaphore\_ipc\_rx1 -PASSED

To turn on all the available stress types:

mlxfwstress -d mt4119\_pciconf0 -t ALL -o on

Random seed: [

1587969653 ]

-------------------------------------------------

Operation:         [ON]

-------------------------------------------------

Turning ON stress type: INVALIDATE\_INTERNAL\_CACHE\_CQ

-PASSED

Turning ON stress type: INVALIDATE\_INTERNAL\_CACHE\_GENERAL\_1

- -PASSED

Turning ON stress type: INVALIDATE\_INTERNAL\_CACHE\_QP

- -PASSED

Turning ON stress type: INVALIDATE\_INTERNAL\_CACHE\_RX\_1

- -PASSED

Turning ON stress type: INVALIDATE\_INTERNAL\_CACHE\_RX\_2

- -PASSED

Turning ON stress type: INVALIDATE\_INTERNAL\_CACHE\_RX\_3

- -PASSED

Turning ON stress type: INVALIDATE\_INTERNAL\_CACHE\_RX\_4

- -PASSED

Turning ON stress type: INVALIDATE\_INTERNAL\_CACHE\_RX\_5

- -PASSED

Turning ON stress type: INVALIDATE\_INTERNAL\_CACHE\_SX1

- -PASSED

Turning ON stress type: INVALIDATE\_INTERNAL\_CACHE\_SX2

- -PASSED

Turning ON stress type: INVALIDATE\_INTERNAL\_CACHE\_SX3

- -PASSED

## Turning O Stress Types

To turn o a specic stress type:

mlxfwstress -d mt4103\_pciconf0 -o off -t STOP\_CE\_INSTAGE\_EQE

-------------------------------------------------

Operation: [OFF]

-------------------------------------------------

Turning OFF stress type: stop\_ce\_instage\_eqe -PASSED

To turn o a set of stress types:

mlxfwstress -d mt4103\_pciconf0 -o off -t

```
STOP_CE_INSTAGE_EQE,STOP_QPC_MISS_MACHINE_3,LOCK_SEMAPHORE_IPC_RX1 -------------------------------------------------Operation: [OFF] -------------------------------------------------Turning OFF stress type: stop_ce_instage_eqe -PASSED Turning OFF stress type: stop_qpc_miss_machine_3 -PASSED Turning OFF stress type: lock_semaphore_ipc_rx1 -PASSED
```

## Querying the Stress Types

To query the state of all stress types:

```
mlxfwstress -d mt4117_pciconf0 -o query -t ALL ------------------------------------------------- Operation:         [QUERY] ------------------------------------------------- Querying stress type: INVALIDATE_INTERNAL_CACHE_CQ - ENABLED Querying stress type: INVALIDATE_INTERNAL_CACHE_GENERAL_1 - ENABLED Querying stress type: INVALIDATE_INTERNAL_CACHE_QP - ENABLED Querying stress type: INVALIDATE_INTERNAL_CACHE_RX_1 - ENABLED Querying stress type: INVALIDATE_INTERNAL_CACHE_RX_2 - ENABLED Querying stress type: INVALIDATE_INTERNAL_CACHE_RX_3 - ENABLED Querying stress type: INVALIDATE_INTERNAL_CACHE_RX_4 - ENABLED
```

| Querying      | stress        | type:         | INVALIDATE_INTERNAL_CACHE_RX_5   | -             |
|---------------|---------------|---------------|----------------------------------|---------------|
| NOT SUPPORTED | NOT SUPPORTED | NOT SUPPORTED | NOT SUPPORTED                    | NOT SUPPORTED |
| Querying      | stress        | type:         | INVALIDATE_INTERNAL_CACHE_SX1    | -             |
| ENABLED       | ENABLED       | ENABLED       | ENABLED                          | ENABLED       |
| Querying      | stress        | type:         | INVALIDATE_INTERNAL_CACHE_SX2    | -             |
| ENABLED       | ENABLED       | ENABLED       | ENABLED                          | ENABLED       |
| Querying      | stress        | type:         | INVALIDATE_INTERNAL_CACHE_SX3    | -             |
| ENABLED       | ENABLED       | ENABLED       | ENABLED                          | ENABLED       |

## Hang Types

## ConnectX-4/ConnectX-4 Lx/ConnectX-5 Adapter Cards Hang Types

The following are the hang types available for ConnectX-4/ConnectX-4 Lx/ConnectX-5 adapter cards:

| Category   | Stress Type   | Description                     | Notes                                                                                                                        |
|------------|---------------|---------------------------------|------------------------------------------------------------------------------------------------------------------------------|
| Hang FW/HW | FFSER         | Initialize FaultInjector object | This hang type is supported in BlueField-2 device only. No extra ag is required. This type requires the following extra ags: |

```
mlxfwstress -d  mt4115_pciconf0 -o on --hang-type STOP_RX_PER_PRIO --extra %STOP_RX_PER_PRIO[ 0x00100FF ] Random seed: [ 1588056318 ] -------------------------------------------------Operation:         [ON] -------------------------------------------------
```

Turning ON hang type: STOP\_RX\_PER\_PRIO

PASSED

To turn this Hang Type, the command must be executed in the following format:

Example:

mlxfwstress -d mt4115\_pciconf0 -o on --hang-type STOP\_RX\_PER\_PRIO --extra % STOP\_RX\_PER\_PRIO [ 0x000100FF ]

output:

Random seed: [

1573642282 ]

-------------------------------------------------

Operation: [ON]

-------------------------------------------------

Turning ON hang type: STOP\_RX\_PER\_PRIO-PASSED

## Turning On Hang Types

To turn on a specic hang type:

mlxfwstress -d mt4103\_pciconf0 -o on --hang-type HANG\_SX1

-------------------------------------------------

Operation: [ON]

-------------------------------------------------

Turning ON hang type: Sx1 -PASSED

To turn on a set of hang types:

mlxfwstress -d mt4103\_pciconf0 -o on --hang-type HANG\_SX1,HANG\_RX1

-------------------------------------------------

-

Operation: [ON]

-------------------------------------------------

Turning ON hang type: Sx1 -PASSED

Turning ON hang type: Rx1 -PASSED

## Turning O Hang Types

To turn o a specic hang type:

mlxfwstress -d mt4103\_pciconf0 -o off --hang-type HANG\_SX1

-------------------------------------------------

Operation: [OFF]

-------------------------------------------------

Turning OFF hang type: Sx1 -PASSED

To turn o a set of hang types:

mlxfwstress -d mt4103\_pciconf0 -o off --hang-type HANG\_SX1,HANG\_RX1

-------------------------------------------------

Operation: [OFF]

-------------------------------------------------

Turning OFF hang type: Sx1 -PASSED

Turning OFF hang type: Rx1 -PASSED

## Querying the Hang Types

To query the state of all hang types:

```
mlxfwstress -d mt4103_pciconf0 -o query --hang-type ALL
```

```
-------------------------------------------------Operation: [QUERY] -------------------------------------------------Querying hang type: Sx1 -ENABLED Querying hang type: Rx1 -ENABLED Querying hang type: Tx -ENABLED Querying hang type: Rx -ENABLED
```

## Clearing all Stress/Hang Types

To clear all stress/hang types:

```
mlxfwstress - d mt4103_pciconf0 -o clear_all -------------------------------------------------Operation: [CLEAR_ALL] -------------------------------------------------Turning OFF hang type: Sx1 -PASSED Turning OFF hang type: Rx1 -PASSED Turning OFF hang type: Tx -PASSED Turning OFF hang type: Rx -PASSED Turning OFF stress type: stop_ce_instage_eqe -PASSED Turning OFF stress type: stop_sxp_vl_arb_port1 -PASSED Turning OFF stress type: stop_sxp_vl_arb_port2 -PASSED Turning OFF stress type: stop_edbh -PASSED Turning OFF stress type: stop_idbh -PASSED Turning OFF stress type: stop_qpc_miss_machine_0 -PASSED Turning OFF stress type: stop_qpc_miss_machine_1 -PASSED Turning OFF stress type: stop_qpc_miss_machine_2 -PASSED Turning OFF stress type: stop_qpc_miss_machine_3 -PASSED Turning OFF stress type: lock_cegw -PASSED Turning OFF stress type: lock_obgw_tpt -PASSED
```

```
Turning OFF stress type: lock_obgw_tcu -PASSED Turning OFF stress type: lock_obgw_sxd -PASSED Turning OFF stress type: lock_qpcgw_rx -PASSED Turning OFF stress type: lock_semaphore_ipc_sx1 -PASSED Turning OFF stress type: lock_semaphore_ipc_rx0 -PASSED Turning OFF stress type: lock_semaphore_ipc_rx1 -PASSED Turning OFF stress type: lock_semaphore_ipc_ldb -PASSED Turning OFF stress type: invalidate_caches -PASSED
```

## Clearing the Semaphore

To clear the semaphore:

```
mlxfwstress -d mt4103_pciconf0 -o clear_semaphore -------------------------------------------------Operation: [CLEAR_SEMAPHORE] -------------------------------------------------Semaphore was cleared successfully
```

## Random Operation

There are two random modes you can choose from:

- Single - gives a set of stress types, in each iteration one stress type is chosen an toggled ON/OFF according to his current state
- Wild - gives a set of stress types, in each iteration a random subset of stress types is chosen and toggled ON/OFF according to their current state

## Setting the Random Mode for the Stress Types

To set the Single Mode:

```
mlxfwstress -d mt4103_pciconf0 -o random --rand-mode single -t STOP_CE_INSTAGE_EQE --stress-delay 0.2 --iterations 10 -------------------------------------------------Operation: [RANDOM] -------------------------------------------------############################################# Random: Iterations delay: 0.2 [sec] Iterations number: 10 Max on time: 1 [sec] ############################################# RANDOM ITERATION: [ 1 ] [stop_ce_instage_eqe]: [ON] , duration since last operation: 0 [ms] RANDOM ITERATION: [ 2 ] [stop_ce_instage_eqe]: [OFF], duration since last operation: 200 [ms] RANDOM ITERATION: [ 3 ] [stop_ce_instage_eqe]: [ON] , duration since last operation: 201 [ms] RANDOM ITERATION: [ 4 ] [stop_ce_instage_eqe]: [OFF], duration since last operation: 200 [ms] RANDOM ITERATION: [ 5 ] [stop_ce_instage_eqe]: [ON] , duration since last operation: 200 [ms] RANDOM ITERATION: [ 6 ] [stop_ce_instage_eqe]: [OFF], duration since last operation: 201 [ms] RANDOM ITERATION: [ 7 ] [stop_ce_instage_eqe]: [ON] , duration since last operation: 200 [ms] RANDOM ITERATION: [ 8 ] [stop_ce_instage_eqe]: [OFF], duration since last operation: 201 [ms]
```

```
RANDOM ITERATION: [ 9 ] [stop_ce_instage_eqe]: [ON] , duration since last operation: 200 [ms] Turning OFF stress type: stop_ce_instage_eqe RANDOM ITERATION: [ 10 ] [stop_ce_instage_eqe]: [ON] , duration since last operation: 200 [ms] ======================================================= Turning off all stress types after random: Turning OFF stress type: stop_ce_instage_eqe
```

- As seen in the example above, after the specied number of iterations, the tool turns o all the stress types.
- The default value for stress-delay is 1 second.
- If no number of iterations was supplied then the user is expected to stop the tool with ctrl+c. The tool turns o all the stress types.

To set the Wild Mode:

```
mlxfwstress -d mt4103_pciconf0 -o random --rand-mode wild -t ALL --stress-delay 0.2 --max-rand-on 1 --iterations 5 -------------------------------------------------Operation: [RANDOM] -------------------------------------------------############################################# Random: Iterations delay: 0.2 [sec] Iterations number: 5 Max on time: 1 [sec] ############################################# RANDOM ITERATION: [ 1 ] [stop_ce_instage_eqe]: [ON] , duration since last operation: 0 [ms]
```

```
[stop_sxp_vl_arb_port2]: [ON] , duration since last operation: 0 [ms] [stop_edbh]: [ON] , duration since last operation: 0 [ms] [stop_idbh]: [ON] , duration since last operation: 0 [ms] [stop_qpc_miss_machine_0]: [ON] , duration since last operation: 0 [ms] [stop_qpc_miss_machine_3]: [ON] , duration since last operation: 0 [ms] [lock_cegw]: [ON] , duration since last operation: 0 [ms] [lock_obgw_tcu]: [ON] , duration since last operation: 0 [ms] [lock_qpcgw_rx]: [ON] , duration since last operation: 0 [ms] [lock_semaphore_ipc_sx1]: [ON] , duration since last operation: 0 [ms] RANDOM ITERATION: [ 2 ] [stop_sxp_vl_arb_port1]: [ON] , duration since last operation: 0 [ms] [stop_edbh]: [OFF], duration since last operation: 203 [ms] [stop_idbh]: [OFF], duration since last operation: 203 [ms] [stop_qpc_miss_machine_3]: [OFF], duration since last operation: 202 [ms] [lock_cegw]: [OFF], duration since last operation: 202 [ms] [lock_obgw_tpt]: [ON] , duration since last operation: 0 [ms] [lock_obgw_tcu]: [OFF], duration since last operation: 203 [ms] [lock_semaphore_ipc_rx0]: [ON] , duration since last operation: 0 [ms] [lock_semaphore_ipc_rx1]: [ON] , duration since last operation: 0 [ms] [lock_semaphore_ipc_ldb]: [ON] , duration since last operation: 0 [ms] RANDOM ITERATION: [ 3 ] [stop_ce_instage_eqe]: [OFF], duration since last operation: 406 [ms] [stop_sxp_vl_arb_port2]: [OFF], duration since last operation: 406 [ms]
```

```
[stop_edbh]: [ON] , duration since last operation: 203 [ms] [stop_idbh]: [ON] , duration since last operation: 203 [ms] [stop_qpc_miss_machine_0]: [OFF], duration since last operation: 406 [ms] [stop_qpc_miss_machine_2]: [ON] , duration since last operation: 0 [ms] [lock_obgw_tpt]: [OFF], duration since last operation: 203 [ms] [lock_obgw_sxd]: [ON] , duration since last operation: 0 [ms] [lock_semaphore_ipc_sx1]: [OFF], duration since last operation: 405 [ms] [lock_semaphore_ipc_ldb]: [OFF], duration since last operation: 203 [ms] RANDOM ITERATION: [ 4 ] [stop_sxp_vl_arb_port2]: [ON] , duration since last operation: 203 [ms] [stop_edbh]: [OFF], duration since last operation: 202 [ms] [stop_idbh]: [OFF], duration since last operation: 202 [ms] [stop_qpc_miss_machine_1]: [ON] , duration since last operation: 0 [ms] [stop_qpc_miss_machine_3]: [ON] , duration since last operation: 406 [ms] [lock_obgw_tpt]: [ON] , duration since last operation: 202 [ms] [lock_obgw_tcu]: [ON] , duration since last operation: 406 [ms] [lock_obgw_sxd]: [OFF], duration since last operation: 203 [ms] [lock_semaphore_ipc_sx1]: [ON] , duration since last operation: 203 [ms] [lock_semaphore_ipc_rx1]: [OFF], duration since last operation: 406 [ms] [invalidate_caches]: [ON] , duration since last operation: 0 [ms] Turning OFF stress type: stop_sxp_vl_arb_port1 Turning OFF stress type: stop_sxp_vl_arb_port2 Turning OFF stress type: stop_qpc_miss_machine_1 Turning OFF stress type: stop_qpc_miss_machine_2 Turning OFF stress type: stop_qpc_miss_machine_3
```

```
Turning OFF stress type: lock_obgw_tpt Turning OFF stress type: lock_obgw_tcu Turning OFF stress type: lock_qpcgw_rx Turning OFF stress type: lock_semaphore_ipc_sx1 Turning OFF stress type: lock_semaphore_ipc_rx0 Turning OFF stress type: invalidate_caches RANDOM ITERATION: [ 5 ] [stop_sxp_vl_arb_port2]: [ON] , duration since last operation: 202 [ms] [stop_idbh]: [ON] , duration since last operation: 322 [ms] [lock_obgw_tpt]: [ON] , duration since last operation: 202 [ms] [lock_obgw_tcu]: [ON] , duration since last operation: 202 [ms] [lock_qpcgw_rx]: [ON] , duration since last operation: 202 [ms] [invalidate_caches]: [ON] , duration since last operation: 202 [ms] ======================================================= Turning off all stress types after random: Turning OFF stress type: stop_sxp_vl_arb_port2 Turning OFF stress type: stop_idbh Turning OFF stress type: lock_obgw_tpt Turning OFF stress type: lock_obgw_tcu Turning OFF stress type: lock_qpcgw_rx Turning OFF stress type: invalidate_caches
```

## ConnectX-3/ConnectX-3 Pro Adapter Cards Hang Types

The following are the hang types available for ConnectX-3/ConnectX-3 Pro adapter cards:

| Category   | Stress Type   | Description   | Notes   |
|------------|---------------|---------------|---------|
| Hang FW/HW | HANG_SX1      |               |         |
|            | HANG_RX1      |               |         |

| Category   | Stress Type   | Description   | Notes                                                                                   |
|------------|---------------|---------------|-----------------------------------------------------------------------------------------|
|            | HANG_TX       |               |                                                                                         |
|            | HANG_RX       |               |                                                                                         |
|            | ALL           |               | Hang types that require extra ags are not supported when running with the 'ALL' option. |

## resourcedump Utility

The resourcedump tool extracts and prints data segments generated by the rmware. It is supported in 5th generation NIC's devices. The dump output is used by NVIDIA for debug and troubleshooting.

<!-- image -->

<!-- image -->

<!-- image -->

## Note

Scapy and Pyverbs are no longer resourcedump dependencies. The same functionality has been changed with a C code that is based on the RDMA core included in OFED (v5.7 and up) or Upstream (Kernel v5.14 and up).

## Note

mstresourcedump can be used only if Python 3.x is installed. Using lower versions will result in tool's failure.

- Note

To use the memory mode, the user must install the MLNX\_OFED driver version that includes the rdma-core package, and in addition, must install the scapy package.

## Note

It is important for the user to generate a bin le for debugging and troubleshooting cases when needed by NVIDIA.

## Note

If the rmware version used is not supported, the tool will generate the following error message:

```
'Error: Failed to fetch query data with exception: Failed to send Register RESOURCE DUMP with rc: 515. Exiting...'.
```

## resourcedump Usage

```
resourcedump [-h] [-v] {dump,query}
```

where

| dump          | Dump command                |
|---------------|-----------------------------|
| query         | Query command               |
| -h, --help    | Show help message and exit  |
| -v, --version | Shows tool version and exit |

## resourcedump query Usage

resourcedump query [-h] [-v VIRTUAL\_HCA\_ID] [-m [MEM]] -d DEVICE

## where

| -h, --help            | Show help message and exit                                                                                                 |
|-----------------------|----------------------------------------------------------------------------------------------------------------------------|
| -v, --virtual-hca- id | The virtual HCA (host channel adapter, NIC) ID                                                                             |
| -d, --device          | The device name                                                                                                            |
| -m, --mem             | Perform the dump through memory (OFED with rdma-core dependency). Optionally accepts: [rdma device (for example "mlx5_4")] |

An example of how to run the query command:

| # resourcedump           | query --device /dev/mst/mt4119_pciconf0 __________________________________________________________________   | query --device /dev/mst/mt4119_pciconf0 __________________________________________________________________   | query --device /dev/mst/mt4119_pciconf0 __________________________________________________________________   |
|--------------------------|--------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------|
| Segment Type Dump Params | Segment Type Dump Params                                                                                     | 0x1300 (FULL_EQC) Applicability                                                                              | Special                                                                                                      |
| index1 (EQN)             | index1 (EQN)                                                                                                 | Mandatory                                                                                                    | N/A                                                                                                          |
| num-of-obj1              | num-of-obj1                                                                                                  | N/A                                                                                                          | N/A                                                                                                          |
| index2 (N/A)             | index2 (N/A)                                                                                                 | N/A                                                                                                          | N/A                                                                                                          |
| num-of-obj2              | num-of-obj2                                                                                                  | N/A                                                                                                          | N/A                                                                                                          |

\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

Segment Type 0x1000 (FULL\_QPC)

```
Dump Params                        Applicability    Special Values --------------------------------   --------------   --------------index1 (QPN)                       Mandatory        N/A num-of-obj1                        N/A              N/A index2 (N/A)                       N/A              N/A num-of-obj2                        N/A              N/A … … …
```

## resourcedump dump Usage

```
usage: resourcedump dump [-h] -d DEVICE -s SEGMENT [-v VIRTUAL_HCA_ID] [-i1 INDEX1] [-i2 INDEX2][-n1 NUM_OF_OBJ1] [-n2 NUM_OF_OBJ2] [-de DEPTH] [-b BIN] [-m [MEM]]
```

## where

| -h, --help            | Show help message and exit                                                                                                          |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------|
| -v, --virtual- hca-id | The virtual HCA (host channel adapter, NIC) ID                                                                                      |
| -i1, -- index1        | The rst context index to dump (if supported for this segment)                                                                       |
| -i2, -- index2        | The second context index to dump (if supported for this segment)                                                                    |
| -n1, -- num-of- obj1  | The number of objects to be dumped (if supported for this segment). accepts: ["all", "active", number, depends on the capabilities] |

| -n2, -- num-of- obj2   | The number of objects to be dumped (if supported for this segment). accepts: ["all", "active", number, depends on the capabilities]       |
|------------------------|-------------------------------------------------------------------------------------------------------------------------------------------|
| -de, -- depth          | The depth of walking through reference segments. 0 stands for at, 1 allows crawling of a single layer down the struct, etc. "inf" for all |
| -b, --bin              | The output to a binary le that replaces the default print in hexadecimal, a readable format                                               |
| -d, --device           | The device name                                                                                                                           |
| -s, -- segment         | The segment to dump                                                                                                                       |
| -m, --mem              | Perform the dump through memory (OFED with rdma-core dependency). Optionally accepts: [rdma device (for example "mlx5_4")]                |

## Examples of how to:

- Run the dump command:
- Run the Dump command and save it in bin le:

```
# resourcedump dump --device /dev/mst/mt4119_pciconf0 --segment 0x1200 --index1 0x404 --depth 0 Found 10 segments: -------------------------------------------Segment Type: 0xfffe Segment Size: 16 Bytes Segment Data: 0x0004FFFE 0x00000000 0x00000000 0x101A0111 -------------------------------------------Segment Type: 0xfffa Segment Size: 20 Bytes Segment Data: 0x0005FFFA 0x12000000 0x00000404 0x00000000 0x00000000 -------------------------------------------
```

<!-- image -->

<!-- image -->

```
# resourcedump dump --device /dev/mst/mt4119_pciconf0 --segment 0x1200 --index1 0x404 --depth 0 --bin segment_1200.bin
```

```
write to file:  segment_1200.bin
```

## resourceparse Utility

The resourceparse tool parses and prints data segments content. The parser's output is used by NVIDIA representatives for debugging and troubleshooting.

This tool parses the output of the "resourcedump" tool. There are several parsing methods (see --parser):

- ABD:

This parsing method receives an ADB le and parses each segment data according to the ADB layout of the node with the segment\_id attribute corresponding to the segment.

- Map:

This parsing method assumes that the provided resource-segments represent a memory map by DWORD pairs of address-value, and outputs each pair in a new line (similar to mstdump).

## Note

The tool applicable inputs for parsing can be the resourcedump outputs (bin le or the 'human readable' format'), or the devlink json format output.

- Note

To parse the segments data in the most ecient way, the user must use the most suitable adb le. For the adb le, please contact Support.

## resourceparse Usage

```
resourceparse -d DUMP_FILE [-p RESOURCE_PARSER] [--version] [-o
```

```
OUT] [-v] -a ADB_FILE [-r]
```

## where

| -d, --dump-le          | Location of the dump le used for parsing                                                 |
|------------------------|------------------------------------------------------------------------------------------|
| -p, --parser           | RESOURCE_PARSER: Available options: ['adb', 'map']. Default: 'adb'. see Parsing Methods. |
| -a, --adb-le           | Location of the ADB le                                                                   |
| -h, --help             | Shows this help message and exit                                                         |
| --version              | Shows the tool's version and exit                                                        |
| -o, --out              | Location of the output le                                                                |
| --out-dir              | Location of the output directory, a separate le is created for each segment              |
| -r, --raw              | Prints the raw data in addition to the parsed data                                       |
| --hide-segment- header | Hide segment header during printing                                                      |
| -v                     | Verbosity notice                                                                         |

## Examples:

- How to run basic parsing:

```
# resourceparse --dump-file notice.txt --adb-file fw4119 -rel-16_23_2008.adb
```

```
Parse 4 segments: --------------------------------------------------------------------------------Segment - segment_info ( 0xfffe ) segment_header.segment_type = 0xfffe segment_header.length_dw = 0x4 dump_version = 0x0 hw_version = 0x0 fw_version = 0x1063232c --------------------------------------------------------------------------------Segment - segment_command ( 0xfffa ) segment_header.segment_type = 0xfffa segment_header.length_dw = 0x5 vhca_id = 0x0 segment_called = 0x2000 index1 = 0x21 index2 = 0x0 num_of_obj1 = 0x0
```

```
num_of_obj2 = 0x0 --------------------------------------------------------------------------------Segment - segment_notice ( 0xfff9 ) segment_header.segment_type = 0xfff9 segment_header.length_dw = 0xc syndrome_id = 0x211 notice[ 0 ] = 0x2000 notice[ 1 ] = 0x21 notice[ 2 ] = 0x0 notice[ 3 ] = 0x0 notice[ 4 ] = 0x496e7661 notice[ 5 ] = 0x6c696420 notice[ 6 ] = 0x52657300 notice[ 7 ] = 0x0 notice msg =  !Invalid Res --------------------------------------------------------------------------------Segment - segment_terminate ( 0xfffb )
```

```
segment_header.segment_type = 0xfffb segment_header.length_dw = 0x1 --------------------------------------------------------------------------------
```

- How to run parsing with 'raw' and 'verbosity' options:

```
# resourceparse --dump-file notice.txt --adb-file fw4119 -rel-16_23_2008.adb -raw -v Notice - adb fw version 16.23 . 2008 is used for parsing while dump fw version is 16.99 . 9004 Parse 4 segments: --------------------------------------------------------------------------------Segment - segment_info ( 0xfffe ) segment_header.segment_type = 0xfffe segment_header.length_dw = 0x4 dump_version = 0x0 hw_version = 0x0 fw_version = 0x1063232c RAW DATA:
```

```
DWORD [ 0 -3 ]    : 0x0004FFFE 0x00000000 0x00000000 0x1063232C --------------------------------------------------------------------------------Segment - segment_command ( 0xfffa ) segment_header.segment_type = 0xfffa segment_header.length_dw = 0x5 vhca_id = 0x0 segment_called = 0x2000 index1 = 0x21 index2 = 0x0 num_of_obj1 = 0x0 num_of_obj2 = 0x0 RAW DATA: DWORD [ 0 -3 ]    : 0x0005FFFA 0x20000000 0x00000021 0x00000000 DWORD [ 4 ]      : 0x00000000 --------------------------------------------------------------------------------Segment - segment_notice ( 0xfff9 ) segment_header.segment_type = 0xfff9
```

```
segment_header.length_dw = 0xc syndrome_id = 0x211 notice[ 0 ] = 0x2000 notice[ 1 ] = 0x21 notice[ 2 ] = 0x0 notice[ 3 ] = 0x0 notice[ 4 ] = 0x496e7661 notice[ 5 ] = 0x6c696420 notice[ 6 ] = 0x52657300 notice[ 7 ] = 0x0 RAW DATA: DWORD [ 0 -3 ]    : 0x000CFFF9 0x00000211 0x00000000 0x00000000 DWORD [ 4 -7 ]    : 0x00002000 0x00000021 0x00000000 0x00000000 DWORD [ 8 -11 ]   : 0x496E7661 0x6C696420 0x52657300 0x00000000 notice msg =  !Invalid Res --------------------------------------------------------------------------------Segment - segment_terminate ( 0xfffb )
```

```
segment_header.segment_type = 0xfffb segment_header.length_dw = 0x1 RAW DATA: DWORD [ 0 ]      : 0x0001FFFB --------------------------------------------------------------------------------
```

- How to run parsing and save it into a le:

```
# resourceparse --dump-file notice.txt --adb-file fw4119 -rel-16_23_2008.adb -out out_flie.txt write to file:  out_flie.txt
```

## stedump Utility

The stedump tool is a packet simulator for host NIC steering solutions. It is supported in 5th generation NIC devices and only when using Python v3.4 and above. The dump output of HW steering is used for debugging and troubleshooting.

## Prerequisites

Using the MFT with the --with-pcap option to install stedump utility requires the following third-party dependencies:

- Libraries and header les for the libpcap library
- Libraries and header les for Python development library
- Package Installer for Python (PIP) available

## stedump Usage

```
stedump [-h] --read-file <read_file> [--packet-format <packet_format>] [--output-file <output_file>] [--verbosity <verbosity>] [-v] {live,offline}
```

## Where

| -h, --help      | Show help message and exit                         |
|-----------------|----------------------------------------------------|
| --version       | Show version information and exit                  |
| --packet-format | Species the I/O packet le format (default: hex)    |
| --output-le     | Redirect the output to specic le (default: stdout) |
| --verbosity     | Increase output verbosity (default: 0)             |
| --read-le       | Species the packet(s) lename to read from          |
| live            | Run in live mode.                                  |
| oine            | Run in oine mode.                                  |

There are three kind of packet formats:

1. hex - Represents one or more packets separated by a newline in hexadecimal format.
2. pcap - Represents one or more packets in packet capture format.
3. raw - Represents a single packet in binary data format.

<!-- image -->

<!-- image -->

## Note

The pcap packet format is not supported by default, and requires installing MFT with the --with-pcap option.

## Note

Oine mode is not supported.

## stedump live Usage

```
stedump live [-h] --device <device> --port <physical_port>
```

```
{egress,ingress}
```

## Where

| -h, --help    | Show help message and exit                         |
|---------------|----------------------------------------------------|
| -d , --device | Perform operation for a specied MST device         |
| --port        | Species the physical port number                   |
| egress        | Species the packet source to be egress for TX ows  |
| ingress       | Species the packet source to be ingress for RX ows |

## stedump live egress Usage

```
stedump live egress [-h] [--reg-a <reg_a_value>] [--virtual-hcaid <virtual_hca_id>] [--sqn <sqn>] [--force-loopback] [--specialroot]
```

## Where

| -h, --help       | Show help message and exit                         |
|------------------|----------------------------------------------------|
| --reg-a          | Species steering register A value (default: 0)     |
| --virtual-hca-id | Species the source virtual HCA ID (default: 0)     |
| --sqn            | Species the send queue context number (default: 0) |

| --force-loopback   | species whether to use QP force loopback   |
|--------------------|--------------------------------------------|
| --special-root     | species whether to use QP special root     |

## An example of how to run the egress (TX) packet ow:

```
# stedump --read-file tcp.hex live --device /dev/mst/mt4119_pciconf0 --port 0 egress PACKET_DATA C0 C1 C2 C3 C4 C5 A0 A1 A2 A3 A4 A5 08 00 45 00 00 28 00 00 40 00 40 06 34 CB 01 01 01 01 02 02 02 02 10 E1 22 3D 00 00 BA BA 00 00 DE DA 51 23 FF FF AD 29 00 00 STE_MASKED[ 1 ] OUTER: source_qp: 0x40 [HIT] - hit_ix= 0x6e polarity STE_MASKED[ 2 ] OUTER: encapsulation_type: ROCE [HIT] - hit_ix= 0x6d polarity STE_MASKED[ 3 ] : Always Hit [HIT] - hit_ix= 0x2000001a
```

```
STE_MASKED[ 4 ] : Always Hit [HIT] - hit_ix= 0xf0000000 STE_MASKED[ 5 ] : Always Hit [HIT] - hit_ix= 0xf0000009 STE_MASKED[ 6 ] OUTER: dmac: c0:c1:c2:c3:c4:c5, l3_type: IPV4 [HIT] - hit_ix= 0xf000000e STE_MASKED[ 7 ] OUTER: sip: 1.1 . 1.1 [ACTION] - COUNT { flow_counter_id= 0x801199 , gvmi= 0x0 } [ACTION] - MODIFY_HEADER { number_of_re_write_actions: 11 , ix= 0x57 } [HIT] - hit_ix= 0x1a44c STE_MASKED[ 8 ] : Always Hit [ACTION] - COUNT { flow_counter_id= 0x2a , gvmi= 0x0 }
```

```
[ACTION] - WIRE {  } [HIT] - hit_ix= 0x0
```

```
[ACTION] - SX TERMINATOR { WIRE  } - STEERING_HOPS -8
```

## An example of how to run the ingress (RX) packet ow:

```
# stedump --read-file tcp.hex live --device /dev/mst/mt4119_pciconf0 --port 0 ingress PACKET_DATA E0 E1 E2 E3 E4 E5 A0 A1 A2 A3 A4 A5 08 00 45 00 00 5E 00 00 40 00 40 11 34 8A 01 01 01 01 02 02 02 02 04 D2 17 C1 00 4A DC C1 01 80 65 58 CC CE 23 00 61 61 61 61 B0 B1 B2 B3 B4 B5 A0 A1 A2 A3 A4 A5 08 00 45 00 00 28 00 00 40 00 40 06 34 CB 01 01 01 01 02 02 02 02 10 E1 22 3D 00 00 BA BA 00 00 DE DA 51 23 FF FF AD 29 00 00 STE_MASKED[ 1 ] OUTER: encapsulation_type: ROCE [ACTION] - COUNT { flow_counter_id= 0x29 , gvmi= 0x0 }
```

```
[HIT] - hit_ix= 0x2000001a polarity STE_MASKED[ 2 ] : Always Hit [HIT] - hit_ix= 0xf0000000 STE_MASKED[ 3 ] : Always Hit [HIT] - hit_ix= 0xf0000009 STE_MASKED[ 4 ] OUTER: dmac: e0:e1:e2:e3:e4:e5, l3_type: IPV4 [HIT] - hit_ix= 0xf000000f STE_MASKED[ 5 ] OUTER: sip: 1.1 . 1.1 [ACTION] - COUNT { flow_counter_id= 0x801199 , gvmi= 0x0 } [ACTION] - DECAP { L2 } [ACTION] - MODIFY_HEADER { number_of_re_write_actions: 1 , ix= 0xd7 } [HIT] - hit_ix= 0xa00001a5 STE_MASKED[ 6 ] : Always Hit
```

```
[HIT] - hit_ix= 0xa00001a2 STE_MASKED[ 7 ] : Always Hit [ACTION] - QP { gvmi= 0x0 ,qp= 0x108d } [HIT] - hit_ix= 0x0 [ACTION] - RX TERMINATOR {  } - STEERING_HOPS -7
```

## Cable Utilities

MFT can work against the cables that are connected to the devices on the machine, or in the InniBand fabric in the following scenarios:

- Accessing the cable using the local PCI device. Supported in:
- ConnectX-4 and newer devices
- All the platforms
- Accessing the cable using the IB fabric. Supported in:
- All the devices
- Linux and Windows since IB driver is required
- Supported cables are all QSFP and SFP

## Cable Discovery

## How to Discover the Cables

To discover the cables that are connected to the local devices:

```
mst cable add
```

This command will scan all the local PCI devices and try to discover cable connected to each port.

To expand the discovery to include also the IB fabric, use the "--with\_ib" ag. This ag by default will scan all the ib devices from the ibstat/ibv\_devices output. To run only a specic interface and port, the interface or the port should be specied after the ag.

Examples:

To scan all the fabric:

```
mst cable add --with_ib
```

To scan a specic interface:

```
mst cable add --with_ib mlx4_0
```

or:

```
mst cable add --with_ib mlx4_0 1
```

## Representing the Cables in mst Status

## Local Cables

The name of the cable will be the same name as the mst-device/PCI-device with \_cable\_&lt;port&gt;.

Examples:

```
mst cable add -I- Added 2 cable devices. mst status MST modules: … Cables: -------------------mt4115_pciconf0_cable_0 mt4115_pciconf0.1_cable_1
```

## Remote Cables

When using the '--with\_ib' ag, the name of the cable devices are created the same as the Inband devices with \_cable.

```
> mst cable add --with_ib -I- Added 4 cable devices .. > mst status Cables: -------------------CA_MT4113_HCA-4_lid-0x0002 ,mlx5_0,1_cable CA_MT4115_HCA-2_lid-0x0001 ,mlx5_0,1_cable mt4115_pciconf0_cable_0 mt4115_pciconf0_cable_1
```

## Working with Cables

The following are the tools that can work with cables: mstdump, mlxdump and mlxcables.

The below are examples using the tools mentioned above.

## mstdump

```
mstdump mt4115_pciconf0_cable_0 0x00000000 0x0002060d 0x00000004 0x00000000 0x00000008 0x00000000 0x0000000c 0x00000000 0x00000010 0x00000000 0x00000014 0x4a340000 0x00000018 0x8b7f0000 0x0000001c 0x00000000 0x00000020 0xc0210000 0x00000024 0x901aa61d 0x00000028 0x6dc9521c 0x0000002c 0xe2d12fca … … …
```

## mlxdump

```
# mlxdump -d mt4115_pciconf0_cable_0 snapshot -I- Dumping crspace... -I- crspace was dumped successfully -I- Dump file "mlxdump.udmp" was generated successfully
```

For the mlxcables example, refer to section mlxcables.

## mlxcables - Cables Tool

The mlxcables tool allows users to access the cables and do the following:

- Query the cable and get its IDs
- Read specic addresses in the EEPROM
- Read a specic register by its name. Supported registers are received by the tool (depends on the cable type)
- Dump all the cable EEPROM bytes in RAW format
- Upgrade the FW image on the cable uC (Only on cables that support ISSU)

## mlxcables Synopsis

```
[-d|--dev <DeviceName>] [-h|--help] [-v|--version] [-q|--query] [--DDM] [-r|--read] [--print_raw] [--dump] [-b|--bytes_line <bytesPerLine>] [-p|--page <pageNum>] [-o|--offset <pageOffset>] [-l|--length <length>] [-a|--address <address>] [-y|--yes] [--no] [--read_reg <Register>] [--read_all_regs] [--show_all_regs] [--customization <Customization_type>]
```

where:

| -d&#124;--dev <DeviceName>   | Perform operation for specied cable   |
|------------------------------|---------------------------------------|
| -h&#124;--help               | Show this message and exit            |
| -v&#124;--version            | Show the executable version and exit  |
| -q&#124;--query              | Query cable info                      |
| --DDM                        | Get cable DDM query                   |
| -r&#124;--read               | Read from cable                       |
| --print_raw                  | Print bytes in raw format             |
| --dump                       | Dump all cable pages in RAW format    |

| -b&#124;--bytes_line <bytesPerLine>   | Bytes per line in the raw print (multiples of 4, default: 4)   |
|---------------------------------------|----------------------------------------------------------------|
| -p&#124;--page <pageNum>              | Specic Page number to do the read/write operation              |
| -o&#124;--oset <pageOset>             | Specic Page oset                                               |
| -l&#124;--length <length>             | Length of the needed data in bytes to read (default: 1 Byte)   |
| -a&#124;--address <address>           | Address (Replacement for page+oset)                            |
| --read_reg <Register>                 | Read register from cable                                       |
| --read_all_regs                       | Read all registers from cable                                  |
| --show_all_regs                       | Show all registers in the cable                                |
| --customization <customization_type>  | Show cable specic customization                                |

## Notes:

- For QSFP transceivers, the tool reads the address from I2C address of 0x50. For further information, please see spec SFF8636.
- For SFP transceivers, the tool reads from I2C address 0x50 and names it page 0. When reading from I2C address 0x51 the pages will be read as page &lt;x+1&gt;, for example:
- I2C address 0x51 page 0 will be referred in the tool as page 1.
- I2C address 0x51 page 1 will be referred in the tool as page 2. For further information, please see spec SFF8472.

## Examples:

To read specic byte/s in the cable pages:

```
mlxcables -d mt4115_pciconf0_cable_0 -r -p 0 -o 165 -l 3 Page[ 0 ].Byte[ 165 ] = 0x00 Page[ 0 ].Byte[ 166 ] = 0x02 Page[ 0 ].Byte[ 167 ] = 0xc9
```

Another way to read from a specic page is to use the '--address &lt;ADDR&gt;' ag where ADDR=0x&lt;PAGE&gt;&lt;OFFSET&gt;, for example to read the same bytes with -a:

```
mlxcables -d mt4115_pciconf0_cable_0 -r -a 0x00A5 -l 3 Page[ 0 ].Byte[ 165 ] = 0x00 Page[ 0 ].Byte[ 166 ] = 0x02 Page[ 0 ].Byte[ 167 ] = 0xc9
```

To read in raw format:

```
# mlxcables -d mt4115_pciconf0_cable_0 -r -p 0 -o 128 -l 12 --print_raw 128 : 0d 8c 23 81 132 : 00 00 00 00 136 : 00 00 00 05
```

To control Bytes per line, use -b:

```
# mlxcables -d mt4115_pciconf0_cable_0 -r -p 0 -o 128 -l 12 --print_raw -b 8 128 : 0d 8c 23 81 00 00 00 00 136 : 00 00 00 05
```

To query the cable:

```
mlxcables -d mt4115_pciconf0_cable_0 -q Cable name    : mt4115_pciconf0_cable_0 FW version    : 2.2 . 550 FW Dev ID     : 0x21 FW GW version : Legacy
```

```
-------- Cable EEPROM -------- Identifier    : QSFP+ (0dh) Technology    : 1550 nm DFB (50h) Compliance    : 40G Active Cable (XLPPI), 100G AOC or 25GAUI C2M AOC. Providing a worst BER of 10 ^(- 12 ) or below Wavelength    : 1550 nm OUI           : 0x0002c9 Vendor        : Mellanox Serial number : MT1602FT00022 Part number   : MFS1200-E003 Revision      : AB Temperature   : 54 C Length        : 3 m
```

Get the DDM query of the cable:

```
# mlxcables -d mt4115_pciconf0_cable_0 --DDM Cable DDM: ----------
```

```
Temperature : 37C Voltage     : 3 .3010V RX Power    : 0 .6712dBm TX Power    : 0 .8877dBm TX Bias     : 6 .7500mA ----- Flags ----Temperature: Alarm high   : 0 Warning high : 0 Warning low  : 0 Alarm low    : 0 Voltage: Alarm high   : 0 Warning high : 0 Warning low  : 0
```

```
Alarm low    : 0 RX/TX Power and TX Bias: RX Power alarm high  : 0 RX Power warning high: 0 RX Power warning low : 0 RX Power alarm low   : 0 TX Power alarm high  : 0 TX Power warning high: 0 TX Power warning low : 0 TX Power alarm low   : 0 TX Bias alarm high   : 0 TX Bias warning high : 0 TX Bias warning low  : 0 TX Bias alarm low    : 0 ----- Thresholds ----Temperature high alarm threshold   : 80C Temperature high warning threshold : 70C Temperature low warning threshold  : 0C Temperature low alarm threshold    : -10C Voltage high alarm threshold  : 3 .5000V Voltage high warning threshold: 3 .4650V Voltage low warning threshold : 3 .1350V Voltage low alarm threshold   : 3 .1000V RX Power high alarm threshold : 5 .3999dBm RX Power high warn threshold  : 2 .4000dBm RX Power low warn threshold   : 10 .3012dBm RX Power low alarm threshold  : 13 .3068dBm TX Power high alarm threshold : 5 .3999dBm TX Power high warn threshold  : 2 .4000dBm TX Power low warn threshold   : 8 .4013dBm TX Power low alarm threshold  : 11 .4026dBm TX Bias high alarm threshold  : 8 .5000mA
```

```
TX Bias high warn threshold   : 8 .0000mA TX Bias low warn threshold    : 6 .0000mA TX Bias low alarm threshold   : 5 .4920mA
```

To read by register name:

Get the list of the supported registers.

```
mlxcables -d mt4115_pciconf0_cable_0 --show_all_regs Available registers per page: ==================================================== page00_high registers: ==================================================== identifier     | ext_identifier | connector_type | .. .. .. vendor_oui     | ..
```

Read the register with the register name you choose (e.g. vendor\_oui, identier).

```
mlxcables -d mt4115_pciconf0_cable_0 --read_reg vendor_oui vendor_oui = 0x0002c9 mlxcables -d mt4115_pciconf0_cable_0 --read_reg identifier identifier = 0x0d
```

To read all the Eeprom of the cable:

```
mlxcables -d mt4115_pciconf0_cable_0 --read_all_regs Available registers per page: ==================================================== page00_high registers: ==================================================== identifier | 0x0d ext_identifier | 0x06 connector_type | 0x02 .. .. .. vendor_oui | 0x0002c9 ..
```

This will print the same tables as "--show\_all\_regs" but with the data that was read.

To dump all the cable's pages in raw format:

```
# mlxcables -d mt4115_pciconf0_cable_0 --dump -b 16 +----------------------------------------+ | Page: 0x00 , Offset: 000 , Length: 0x80 | +----------------------------------------+ 000 : 0d 06 00 f0 00 00 00 00 00 00 00 00 00 00 00 00 016 : 00 00 00 00 00 00 29 a7 00 00 80 7d 00 00 00 00 032 : 00 00 37 fa 26 2a 33 68 1c 0c b3 f9 b2 76 c2 fc 048 : c1 3e 00 00 00 00 00 00 00 00 00 00 00 00 00 00 064 : 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 080 : 00 00 00 00 00 00 00 00 00 00 00 00 00 01 00 00 096 : 00 00 00 00 00 00 00 00 00 00 00 00 00 00 08 00 112 : 00 10 00 00 00 00 00 00 00 00 00 00 00 00 00 00 +----------------------------------------+ | Page: 0x00 , Offset: 128 , Length: 0x80 | +----------------------------------------+
```

```
128 : 0d cc 23 81 00 00 00 00 00 00 00 05 ff 00 00 00 144 : 00 00 03 50 4d 65 6c 6c 61 6e 6f 78 20 20 20 20 160 : 20 20 20 20 1f 00 02 c9 4d 46 53 31 32 30 30 2d 176 : 45 30 30 33 20 20 20 20 41 43 79 18 27 10 46 be 192 : 18 07 f5 96 4d 54 31 36 31 33 46 54 30 30 36 39 208 : 36 20 20 20 31 36 30 32 32 32 00 00 00 00 67 a9 224 : 36 30 33 46 4d 41 32 30 33 47 31 34 32 38 20 20 240 : 00 00 00 00 00 00 00 00 00 00 01 00 10 00 00 00 +----------------------------------------+ | Page: 0x03 , Offset: 128 , Length: 0x80 | +----------------------------------------+ 128 : 50 00 f6 00 46 00 00 00 00 00 00 00 00 00 00 00 144 : 88 b8 79 18 87 5a 7a 76 00 00 00 00 00 00 00 00 160 : 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 176 : 87 71 01 d3 43 e2 03 a5 00 00 00 00 00 00 00 00 192 : 87 71 02 d4 43 e2 05 a5 00 00 00 00 00 00 00 00 208 : 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 224 : a7 03 00 00 00 00 00 00 00 00 00 00 77 77 11 11 240 : 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00 00
```

## MTUSB Cable Board

The mlxcables tool supports reading cable data directly via i2c when the cable is connected to a dedicated board. The board is connected to the host with an MTUSB adapter.

Examples on a Windows machine:

After adding the cables using 'mst cable add' the following mst status is presented:

```
mst status MST devices: ------------mtusb1
```

```
Cable MST devices: -------------------mtusb-1_cable
```

Query the cable:

```
mlxcables -d mtusb-1_cable Querying Cables .... Cable # 1 : ---------Cable name    : mtusb-1_cable FW version    : 2.0 . 208 FW Dev ID     : 0x20 FW GW version : Legacy -------- Cable EEPROM -------Identifier    : QSFP+ (0dh) Technology    : 850 nm VCSEL (00h) Compliance    : 40G Active Cable (XLPPI), 100G AOC (Active Optical Cable) or 25GAUI C2M AOC. Wavelength    : 850 nm OUI           : 0x0002c9 Vendor        : Mellanox Serial number : MT1707FT01544 Part number   : MFA1A00-E001 Revision      : A1 Temperature   : 31 C Length        : 1 m
```

Read from a specic address:

```
mlxcables -d mtusb-1_cable -r -p 0 -o 165 -l 3 Page[ 0 ].Byte[ 165 ] = 0x00 Page[ 0 ].Byte[ 166 ] = 0x02
```

## Troubleshooting

You may be able to easily resolve the issues described in this section. If a problem persists and you are unable to resolve it yourself please contact your NVIDIA representative or Support.

## General Related Issues

| Issue                                                                                                                                        | Cause                                                                                                                                                                                     | Solution                                                                                                          |
|----------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------|
| Adapter is no longer identied by the operating system after rmware upgrade                                                                   | Happens due to burning the wrong rmware on the adapter, rmware corruption or adapter's hardware failure.                                                                                  | Power cycle the server. If the issue persists, extract the adapter and contact Support                            |
| Server is booting in loop/not completing boot after performing adapter rmware upgrade                                                        | Happens due to burning the wrong rmware on the adapter, rmware corruption or adapter's hardware failure.                                                                                  | Extract the adapter and contact Support                                                                           |
| Some of the 5th generation (Group II) devices are represented with only one mst device (dev/mst/mt4113_pciconfx) in the output of mst status | For 5th generation (Group II) devices, there is only one method available for accessing the hardware. For example, Connect- IB device is represented bydev/mst/mt4113_pciconfx mst device | When querying a 5th generation (Group II) device, use the conf mst device (for example: dev/mst/mt4113_pci confx) |
| Enabling hardware access after conguring new secure host key, fails                                                                          | The new conguration of the secure host key was not loaded by the driver                                                                                                                   | Restart the driver before enabling the hardware access again                                                      |
| MFT tools fail on PCI device with the following errors: Operation not permitted Failed to identify device Failed to detect device ID         | Tools PCI semaphore might be locked due to unexpected process shutdown.                                                                                                                   | Run the following command: # mcra -c <mst_pci_device> *Supported on MFT- 4.4.0 and newer versions.                |

| Issue                                               | Cause   | Solution   |
|-----------------------------------------------------|---------|------------|
| Unknown device No such device Failed to open device |         |            |

## mlxcong Related Issues

| Issue                                                                                                                    | Cause                                                                                                              | Solution                                                                                                    |
|--------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------|
| Server not booting after enabling SRIOV with high number of VFs                                                          | Setting number of VFs larger than what the Hardware and Software can support may cause the system to cease working | To solve this issue: 1. Disable SRIOV in bios 2. Reboot server 3. Change num of VFs 4. Enable SRIOV in bios |
| When Querying for current conguration on ConnectX-3/ ConnectX- 3Pro, some of the parameters are shown as 'N/A'           | The current rmware on the device does not support showing the device's default conguration                         | Update to the latest rmware                                                                                 |
| After resetting conguration using the tool on 5th generation (Group II) devices, the conguration's value does not change | Firmware loads the default conguration only upon reboot                                                            | Reboot the server                                                                                           |

## Installation Related Issues

| Issue                                                                                                                            | Cause                | Solution                                                                                                                                                                           |
|----------------------------------------------------------------------------------------------------------------------------------|----------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Unable to install the tool package on ESXi platform and the following message is printed on the screen: Got no data from process | Insucient privileges | 1. Copy the tool's package to /tmp/vmware and continue with the installation. If the issue persists, reboot the ESX server and try again 2. Use full le path of the tool's package |

| Issue                                                                                                                                               | Cause                                                         | Solution                                                                       |
|-----------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------|--------------------------------------------------------------------------------|
|                                                                                                                                                     |                                                               | Note : an additional reboot will be required after completing the installation |
| Unable to install kernel- mft in Linux due to compilation error that contains the following message: 'error: conicting types for 'compat_sigset_t'' | CONFIG_COMPAT might not be enabled in the kernel conguration. | Set the CONFIG_COMPAT to 'y' in the kernel .cong le, and rebuild the kernel.   |

## Firmware Burning Related Issues

| Issue                                                                                                                                                                                                                                                                          | Cause                                  | Solution                                        |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------|-------------------------------------------------|
| The following message is printed on screen when performing rmware update: An update is needed for the ash layout. The operation is not failsafe and terminating the process is not allowed.                                                                                    | A ash alignment operation is required. | Approve the alignment, avoid process interrupt. |
| Firmware update fails with the following message: -E- Burning FS4 image failed: Bad parameter Note: This is a rare scenario.                                                                                                                                                   | Firmware compatibility issue.          | Re-run the burn command with --no_fw_ctrl ag.   |
| The following message is printed on screen when performing rmware update: Shifting between dierent image partition sizes requires current image to be re-programmed on the ash. Once the operation is done, reload FW and run the command again Note: This is a rare scenario. | Firmware compatibility issue.          | Re-load rmware and re- run the burn command.    |

| Issue                                                                                                                                                                                                                                 | Cause                                                                                                                                                                                                                                                           | Solution                                                                                                                                              |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| The following message is printed on screen when trying to query/burn a Connect-IB device: -E- Cannot open Device: /dev/mst/mt4113_pciconf0. B14 Operation not permitted MFE_CMDIF_GO_BIT_BUSY                                         | Using an outdated rmware version with the Connect-IB adapter.                                                                                                                                                                                                   | 1. Unload MLNX_OFED driver: /etc/init.d/openibd stop. 2. Add '-ocr' option to the 'int' command. For example: int -d /dev/mst/mt4113_pciconf 0 -ocr q |
| The following message is reported on screen when trying to remove the expansion ROM using the 'drom' option: -E- Remove ROM failed: The device FW contains common FW/ROM Product Version - The ROM cannot be removed separately.B9    | Updating only the EXP_ROM (FlexBoot) for recent rmware images which requires adding the 'allow_rom_change' option.                                                                                                                                              | Allow '-allow_rom_change' option to the 'int' command. For example: int -d <mst_device> - allow_rom_change drom                                       |
| Burning command fails and the following message is printed on screen: -E- Can not open 06:00.0: Can not obtain Flash semaphore (63). You can run "int -clear_semaphore - d <device>" to force semaphore unlock. See help for details. | Semaphore can be locked for any of the following reasons: Another process is burning the rmware at the same time Failure in the rmware boot Burning process was force- fully killed In a Multi-Host environment, another Host is cur- rently burning the rmware | If no other process is taking place at the same time run the following command: int -d <device> -- clear_semaphore OR Reboot the machine.             |
| Burning tool fails with the following message:                                                                                                                                                                                        | The binary version is incompatible with the burning tool.                                                                                                                                                                                                       | Update MFT to the latest package.                                                                                                                     |

| Issue                                                                                                                                                                                                                                                                                    | Cause                                                                                                                                     | Solution                                                                                                                                                   |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|
| -E- Unsupported binary version (2.0) please update to latest MFT package.                                                                                                                                                                                                                |                                                                                                                                           |                                                                                                                                                            |
| mlxburn tool fails to generate a rmware image and displays the following message: -E- Unsupported MLX le version (2.0) please update to latest MFT package.                                                                                                                              | The MLX le version is incompatible with the image generation tool (mlxburn).                                                              | Update MFT to the latest package.                                                                                                                          |
| mlxburn tool fails to generate a rmware image and displays the following message -E- Perl Error: Image generation tool uses mic (tool) version 1.5.0 that is not supported for creating a bin le for this FW version. FW requires mic version 2.0.0 or above. Please update MFT package. | The MLX le version is incompatible with the image generation tool (mlxburn).                                                              | Update MFT to the latest package.                                                                                                                          |
| Burning tool fails with an error mentioning Firmware time stamping e.g -E- Burning FS3 image failed: Stamped FW version missmatch: 12.16.0212 diers from 12.16.0230                                                                                                                      | The device was set with a timestamp for a dierent rmware version than the one being burnt or the image is stamped with an older timestamp | Either set a newer timestamp on the image than there is on the device, or reset the timestamp completely. int -d <device> ts reset int -i <image> ts reset |
| Burning the image on Controlled FW (default update method: fw_ctrl in 'int -d <device> query full' output), fails with: -E- Burning FS3 image failed: The Digest in the signature is wrong.                                                                                              | The image was changed without calculating the new digest on it with 'int -i <img.bin> sign'.                                              | Run 'int -i <img.bin> sign', and retry.                                                                                                                    |

## Secure Firmware Related Issues

| Issue                                                         | Cause                                                            | Solution   |
|---------------------------------------------------------------|------------------------------------------------------------------|------------|
| Changing device setting such as ROM/ GUIDS using the relevant | Secure Firmware does not allow changes to the device data unless | N/A        |

| Issue                                                                                                                                                                                   | Cause                                                                          | Solution                                                           |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------|--------------------------------------------------------------------|
| int commands result in failure with the following error: -E- <Operation> failed: Unsupported operation under Secure FW                                                                  | burning new Secure Firmware image.                                             |                                                                    |
| Burning tool fails with the following error: -E- Burning FS3 image failed: The component is not signed.                                                                                 | The image is not signed with an RSA authentication.                            | Contact Support to receive a signed rmware image.                  |
| Burning tool fails with the following error: -E- Burning FS3 image failed: Rejected authentication.                                                                                     | The image authentication is rejected.                                          | Contact Support to receive a signed rmware image.                  |
| Burning tool fails with the following error: -E- Burning FS3 image failed: Component is not applicable.                                                                                 | The image does not match the device (Wrong ID).                                | Contact Support to receive the rmware image for the device.        |
| Burning tool fails with the following error: -E- Burning FS3 image failed: The FW image is not secured.                                                                                 | The image is not secured and is not accepted by the device.                    | Contact Support to receive a signed rmware image.                  |
| Burning tool fails with the following error: -E- Burning FS3 image failed: There is no Debug Token installed.                                                                           | The debug rmware was burnt before the debug token was installed on the device. | Install the debug token using mlxcong and then re-burn the rmware. |
| Burning rmware on a secure device fails with one of the following messages: -E- Burning FS3 image failed: Rejected authentication The FW image is not secured The key is not applicable | The image was not secured in a the proper way.                                 | Ask for a secure image with the right keys that match the device.  |
| Secure Firmware fails when using int brom and drom commands.                                                                                                                            | int brom and drom commands are not supported.                                  | N/A                                                                |

| Issue                                                                                                                                                                                                               | Cause                                                             | Solution                                                                                                          |
|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------|
| mlxdump and wqdump debug utilities do not work in Secure Firmware                                                                                                                                                   | A customer support token was not applied.                         | N/A                                                                                                               |
| When the CR space is in read only mode, the tracers may demonstrate an unexpected behavior.                                                                                                                         | A writing permission is required for them to work properly.       | N/A                                                                                                               |
| Applying token on the device fails with one of the following messages: Component is not applicable The manufacturing base MAC was not listed Mismatch FW version Mismatch user timestamp Rejected forbidden version | The token was not generated or signed in the proper way.          | Refer to the section Create Tokens for Secure Firmware and NV LifeCycle to learn how to generate and sign tokens. |
| Burning the rmware using the '--use_dev_rom' ag has no eect and the ROM is replaced with the one on the image.                                                                                                      | Controlled rmware does not support changing boot image component. | Use '--no_fw_ctrl'.                                                                                               |

## Appendixes

- Assigning PSID
- Remote Access to NVIDIA Devices
- Booting HCA Device in Livesh Mode
- Burning a New Device
- Generating Firmware Secure and NV LifeCycle Congurations Files
- Updating Firmware Using ethtool/devlink and .mfa2 File

## Assigning PSID

In some cases, OEMs or board manufacturers may wish to use a specic FW conguration not supplied by NVIDIA. After setting the new FW parameters in an INI le, the user should assign a unique PSID (Parameter Set ID) to this new conguration. The PSID is kept as part of the FW image on the device NVMEM. The rmware burning tools use this eld to retain FW settings while updating FW versions.

This appendix explains how to assign a new PSID for a user customized FW, and how to indicate to the burning tools that a new PSID exists.

<!-- image -->

## Note

Please change FW parameters with caution. A faulty setting of FW parameters may result in undefined behavior of the burnt device.

## PSID Field Structure

The PSID eld is a 16-ascii (byte) character string. If the assigned PSID length is less then 16 characters, the remaining characters are lled with binary 0s by the burning tool.

The table below provides the format of a PSID.

| Vendor Symbol   | Board Type Symbol   | Board Version Symbol   | Parameter Set Number   | Reserved                      |
|-----------------|---------------------|------------------------|------------------------|-------------------------------|
| 3 characters    | 3 characters        | 3 characters           | 4 characters           | 3 characters (lled with '\0') |

Example:

A PSID for NVIDIA MHXL-CF128-T HCA board is MT\_0030000001, where:

MT\_ Vendor symbol

003 MHXL-CF128-T board symbol

000 Board version symbol

## Assigning PSID and Integrating Flow

To assign and integrate the new PSID to produce the new FW:

1. Write the new FW conguration le (in .INI format).
2. Assign it with a PSID in the format described above. Use your own vendor symbol to ensure PSID uniqueness. If you do not know your vendor symbol, please contact your local NVIDIA FAE.
3. Set the PSID parameter in the new FW conguration le.

## Remote Access to NVIDIA Devices

## Burning a Switch In-band Device Using mlxburn

In order to update MT52000 Switch-IB device with a specic GUID (for example, 0xe41d2d03001094b0) using In-Band, the following steps are recommended:

<!-- image -->

## Note

For Linux device names should be listed with the /dev/mst prex. For Windows, no prex is required.

1. Make sure all subnet ports are in the active state. One way to check this is to run opensm, the Subnet Manager.
2. Make sure the local ports are active by running 'ibv\_devinfo'.

```
[root @mymach ]> /etc/init.d/opensmd start opensm start [ OK ]
```

3. Obtain the device LID. There are two ways to obtain it:
1. Using the 'mst ib add' command:

The 'mst ib add'runs the ibdiagnet/ibnetdiscover tool to discover the InniBand fabric and then lists the discovered IB nodes as an mst device. These devices can be used for access by other MFT tools.

```
[root @mymach ]> mst ib add -I- Discovering the fabric - Running: /opt/bin/ibdiagnet -skip all -I- Added 3 in-band devices
```

2. To list the discovered mst inband devices run 'mst status'.
3. Using the ibnetdiscover tool, run:

```
devices[root @mymach ]> mst status MST modules: ------------MST PCI module loaded MST PCI configuration module loaded ... Inband devices: -------------------/dev/mst/CA_MT4103_sw005_HCA-1_lid-0x0001 /dev/mst/CA_MT4115_sw005_HCA-2_lid-0x0002 /dev/mst/SW_MT52000_lid-0x0010 [root @mymach ]>
```

```
ibnetdiscover | grep e41d2d03001094b0 | grep -w Switch Switch 36 "S-e41d2d03001094b0"
```

```
# "SwitchIB Mellanox Technologies" enhanced port 0 lid 16 lmc 0
```

## Note

The resulting LID is given as a decimal number.

4. Run mlxburn with the LID retrieved in Step 3 above to perform the In-Band burning operation.

Burn the Switch-INB device:

```
# mlxburn -d lid0x0010 -fw ./fw-SwitchIB.mlx -I- Querying device ... -I- Using auto detected configuration file: ./MSB7700-E_Ax.ini (PSID = MT_1870110032) -I- Generating image ... Current FW version on flash: 11.0 . 1250 New FW version: 11.0200 . 0120 Burning FS3 FW image without signatures - OK Restoring signature - OK -I- Image burn completed successfully.
```

## In-Band Access to Multiple IB Subnets

In most cases, an adapter is connected to a single InniBand subnet. The LIDs (InniBand Local IDs) on this subnet are unique. In this state, the device access MADs are sent (to the target LID) from the rst active port on the rst adapter on the machine.

In case that the dierent IB ports are connected to dierent IB subnets, source IB port on the local host should be specied explicitly.

The device name would be in the format:

&lt;any-string&gt;lid-&lt;lid-number&gt;[,source adapter name][,source IB port number]

## For example:

- On Linux: lid-3,mlx4\_0,1
- On Windows: lid-3,0,1

Say we have the following setup:

Host H2

<!-- image -->

Host A3

H1 host has 2 adapters. Port 1 of the rst adapter is connected to Switch 1, and port 2 of the second adapter is connected to Switch 2. Since the 2 adapters on the H1 are not connected to the each other, there are 2 separate IB subnets in this setup.

Subnet1 nodes: H1 Switch 1 and H2 Subnet2 nodes: H1 Switch 2 and H3

Running "ibv\_devinfo" command on H1 would list the 2 adapter names. For ConnectX adapters, the names would be mlx4\_0 and mlx4\_1.

Running "mst ib add" would add ib devices from the default port (rst active port on the rst adapter) - only Subnet1 nodes would be listed.

To add the nodes of the second subnet, the source adapter and port should be specied to the "mst ib add" command in the following format:

```
# mst ib add <hca_name> <hca_port>
```

Examples:

Add nodes of both subnets, Run:

```
# mst ib add mlx4_0 1 # mst ib add mlx4_1 2
```

List the devices:

```
# mst status ... /dev/mst/CA_MT25418_H1_HCA-1_lid-0x0001 ,mlx4_0, 1 /dev/mst/CA_MT25418_H2_HCA-1_lid-0x0005 ,mlx4_0, 1 /dev/mst/SW_MT51000_Switch1_lid-0x0003 ,mlx4_0, 1 /dev/mst/CA_MT25418_H1_HCA-1_lid-0x0010 ,mlx4_1, 2 /dev/mst/CA_MT25418_H3_HCA-1_lid-0x0012 ,mlx4_1, 2 /dev/mst/SW_MT51000_Switch2_lid-0x0005 ,mlx4_1, 2
```

## Note

You can use the above device names with the MFT tools.

## MTUSB-1 USB to I2C Adapter

The MTUSB-1 is a USB to I2C bus adapter. This chapter provides the user with hardware and software installation instructions on machines running Linux or Windows operating systems.

MTUSB-1 Device

<!-- image -->

## MTUSB-1 Package Contents

Please make sure that your package contains the items listed and that they are in good condition.

| Item            |   Quantity | Description                                |
|-----------------|------------|--------------------------------------------|
| MTUSB-1 device  |          1 | USB to I2C bus adapter                     |
| USB cable       |          1 | USB_A to USB_B (1.8m)                      |
| I2C cable       |          1 | 9-pin male-to-male cable (1.5m)            |
| Converter cable |          2 | 9-pin female to 3-pin (small/large) (0.3m) |

## System Requirements

The MTUSB-1 is a USB device which may be connected to any Personal Computer with a USB Host Adapter (USB Standard 1.1 or later) and having at least one USB connection port.

## Supported Platforms

MTUSB-1 is supported in Linux and Windows only.

## Hardware Installation

To install the MTUSB-1 hardware, please execute the following steps in the exact order:

1. Connect one end of the USB cable to the MTUSB-1 and the other end to the PC.
2. Connect one end of the I2C cable to the MTUSB-1 and the other end to the system/board you wish to control via the I2C interface. If the system/board uses a 3pin connector instead of a 9-pin connector, connect the appropriate converter cable as an extension to the I2C cable on the 9-pin end, then connect its 3-pin end to the system/board.

## Software Installation

The MTUSB-1 device requires that the MFT package be installed on the machine to which MTUSB-1 is connected; see MFT Installation for installation instructions.

For a Windows machine, it is also required to install the MTUSB-1 driver; visit http://www.diolan.com to download this driver. This driver is required for the rst use of the MTUSB-1 device.

1. Start the mst1 driver. Enter: (Note: This step in not required in Windows.)

```
# mst start        (or mst restart if mst start was run earlier)
```

2. To obtain the list of mst devices, enter:

```
# mst status -v       (or mst restart if mst start was run earlier)
```

If MTUSB-1 has been correctly installed, 'mst status' should include the following device in the device list it generates:

- On Linux: /dev/mst41:00.0/mtusb-1
- On Windows: mtusb-1

## Switch Reprogramming through I2C Port

In order to reprogram the switch through the I2C adapter, follow the steps below:

For MSX1710/MSX67XX Switch systems:

1. Open the bus:
2. Burn the rmware:

```
i2c -a 1 -d 1 /dev/mst/mtusb1 w 0x60 0x20 0x10 i2c -a 1 -d 1 /dev/mst/mtusb1 w 0x62 0x00 0x01
```

```
flint -d /dev/mst/mtusb1 -i ./fw-SX.bin b
```

3. Power cycle the system by unplugging and re-plugging the power cord to load the new rmware.

For MSX6025/6036 Switch systems:

1. Open the bus:
2. Route the I2C bus to the switch device:
3. Burn the rmware:
4. Power cycle the system by unplugging and re-plugging the power cord to load the new rmware.

```
i2c -d /dev/mst/mtusb1 w 0x22 0x1a 0xfb
```

```
i2c -d /dev/mst/mtusb1 w 0x70 0x0 0x1
```

```
flint -d /dev/mst/mtusb1 -i ./fw-SX.bin b
```

## Remote Access to Device by Sockets

The mst device on a machine can be accessed (server side) remotely for debugging purposes using the minimum set of tools from another machine (client side) which may have more tools or faster machine.

To do so:

- The mst server should run on the 'server side machine. Run: 'mst server start'
- The client side should add the mst 'server side'. Run: 'mst remote add &lt;server side machine IP&gt;'

After remote devices are added to the mst list device in the 'client side', you can run any tool that accesses the mst devices of the 'server side' as seen in the example below.

Usage of relevant command:

| Command                             | Description                                                                                                                                                                                        |
|-------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| mst server start [port]             | Starts mst server to allow incoming connection. Default port is 23108                                                                                                                              |
| mst server stop                     | Stops mst server.                                                                                                                                                                                  |
| mst remote add <host- name> [:port] | Establishes connection with a specied host on a specied port (default port is 23108). Adds devices on remote peer to local the devices list. <hostname> may be host name as well as an IP address. |
| mst remote del <host- name> [:port] | Removes all remote devices on a specied hostname. <host- name> [:port] should be specied exactly as in the "mst remote add" command.                                                               |

## Example:

The example below shows how to query the rmware of a device in the server side (machine: mft) from the client side (machine: mft1):

1. Run mst status in the server side:

```
[root @mft ~]# mst status MST modules: ------------MST PCI module loaded MST PCI configuration module loaded MST devices: ------------/dev/mst/mt4099_pciconf0     - PCI configuration cycles access. domain:bus:dev.fn= 0000 :0b: 00.0 addr.reg= 88 data.reg= 92 Chip revision is: B0
```

```
/dev/mst/mt4099_pci_cr0      - PCI direct access. domain:bus:dev.fn= 0000 :0b: 00.0 bar= 0xd2600000 size= 0x100000 Chip revision is: B0 /dev/mst/mtusb1 :            - USB to I2C adapter as I2C master
```

2. Start the mst server in the 'server side':
3. Add mst remote device in the client side:

```
[root @mft ~]# mst server start
```

[root @mft1 ~]# mst remote add mft

4. Show the mst device in the 'client side' which contains remote devices for the 'server side' machine:

```
[root @mft1 ~]# mst status MST modules: ------------MST PCI module loaded MST PCI configuration module loaded MST devices: -----------/dev/mst/mt4099_pciconf0       - PCI configuration cycles access. domain:bus:dev.fn= 0000 :0b: 00.0 addr.reg= 88 data.reg= 92 Chip revision is: 01
```

```
/dev/mst/mt4099_pci_cr0        - PCI direct access. domain:bus:dev.fn= 0000 :0b: 00.0 bar= 0xd2600000 size= 0x100000 Chip revision is: 01 Remote MST devices: -------------------/dev/mst/mft: 23108 , @dev@mst@mt4099_pciconf0 Chip revision is: B0 /dev/mst/mft: 23108 , @dev@mst@mt4099_pci_cr0 Chip revision is: B0 /dev/mst/mft: 23108 , @dev@mst@mtusb -1
```

## 5. Access a remote mst device from the 'client side':

[root @mft1 ~]# flint -d

/dev/mst/mft:

23108

,

@dev@mst@mt4099\_pci\_cr0

q

Image type:      FS2

FW Version:

2.32 . 1092

FW Release Date:

17.8 . 2014

Rom Info:        type=PXE version= 3.5 . 305 cpu=AMD64

Device ID:

4099

Description:     Node             Port1            Port2

Sys image

GUIDs:           0002c90300e6e4e0 0002c90300e6e4e1

0002c90300e6e4e2 0002c90300e6e4e3

MACs:                                 0002c9e6e4e1

0002c9e6e4e2

VSD:             n/a

PSID:            MT\_1090120019

## Accessing Remote InniBand Device by Direct Route MADs

To access IB devices remotely by direct route MADs (except for ConnectX-3 and ConnectX-3 Pro):

1. Make sure the local ports are connected to a node or more:

```
# ibstat
```

or

```
# ibv_devinfo
```

2. Obtain the device direct route path:
3. List the discovered direct route device:

```
# mst ib add --use-ibdr --discover-tool ibnetdiscover mlx5_0 1 -I- Discovering the fabric - Running: ibnetdiscover -s -C mlx5_0 -P 1 -I- Added 2 in-band devices
```

```
# mst status MST modules: ------------MST PCI module loaded MST PCI configuration module loaded MST devices: ------------…. Inband devices: -------------------/dev/mst/CA_MT4113_server1_HCA-3_ibdr-0 ,mlx5_0, 1
```

```
/dev/mst/SW_MT51000_switch1_ibdr-0.2 ,mlx5_0, 1
```

4. Run any tool against the devices above.

```
#flint -d /dev/mst/CA_MT4113_server1_HCA-3_ibdr-0 ,mlx5_0, 2 v FS3 failsafe image / 0x00000038 -0x00000f4f ( 0x000f18 )/ (BOOT2) - OK / 0x00201000 -0x0020101f ( 0x000020 )/ (ITOC_Header) - OK / 0x00203000 -0x0020323f ( 0x000240 )/ (FW_MAIN_CFG) - OK / 0x00204000 -0x0020437f ( 0x000380 )/ (FW_BOOT_CFG) - OK / 0x00205000 -0x002057ff ( 0x000800 )/ (HW_MAIN_CFG) - OK / 0x00206000 -0x002060ff ( 0x000100 )/ (HW_BOOT_CFG) - OK / 0x00207000 -0x002195e3 ( 0x0125e4 )/ (PCI_CODE) - OK / 0x0021a000 -0x0021e3a7 ( 0x0043a8 )/ (IRON_PREP_CODE) - OK / 0x0021f000 -0x00226bab ( 0x007bac )/ (PCIE_LINK_CODE) - OK / 0x00227000 -0x002a888f ( 0x081890 )/ (MAIN_CODE) - OK / 0x002a9000 -0x002a95bf ( 0x0005c0 )/ (POST_IRON_BOOT_CODE) - OK / 0x002aa000 -0x002aa3ff ( 0x000400 )/ (IMAGE_INFO) - OK / 0x002aa400 -0x002b3e7b ( 0x009a7c )/ (FW_ADB) - OK / 0x002b3e7c -0x002b4277 ( 0x0003fc )/ (DBG_LOG_MAP) - OK / 0x002b4278 -0x002b427f ( 0x000008 )/ (DBG_FW_PARAMS) - OK / 0x003fa000 -0x003fbfff ( 0x002000 )/ (NV_DATA) - OK / 0x003fd000 -0x003fd1ff ( 0x000200 )/ (DEV_INFO) - OK / 0x003ff000 -0x003ff13f ( 0x000140 )/ (MFG_INFO) - OK / 0x003ff140 -0x003ff13f ( 0x000000 )/ (VPD_R0) - OK FW image verification succeeded. Image is bootable.
```

## Booting HCA Device in Livesh Mode

In case a MLNX HCA fails to boot properly, and is not being identied by the system due to a corrupt rmware, the user is able to boot the card in livesh mode, which allows reburning of the ash device in order to restore the device into functional mode.

The device can also be forced into booting in livesh mode (only when supported on the board). To do so, a direct access to the card is needed. By connecting the two ash present pins using a jumper while the machine is powered o, the card will boot in "ash not present" mode (the rmware will not be loaded from the ash) i.e livesh.

## Booting Card in Livesh Mode

To boot the card in livesh mode:

1. Power o the machine.
2. Locate the Flash preset pins on the HCA.
3. Close the two pins using a jumper.
4. Power on the machine.

## Booting Card in Normal Mode

To boot the card in normal mode:

1. Power o the machine.
2. Take o the jumper connected to the Flash Present pins on the HCA.
3. Power on the machine.

## Common Locations of Flash Present Pins

The following photos show common locations of the Flash Present pins.

<!-- image -->

## Note

Existence and location of Flash Present pins depends on the board manufacture.

<!-- image -->

<!-- image -->

## Burning a New Device

Select the appropriate method depending upon your device model.

- Connect-IB Adapter Card
- ConnectX-4 onwards Adapter Cards Family
- Spectrum or Switch-IB 2 Switch Systems
- Switch-IB Switch System

## Connect-IB Adapter Card

When burning a ash for the rst time, the initial image should contain the correct GUIDs and VPD for the device. Subsequent rmware updates will not change these initial setting.

<!-- image -->

## Note

int for OEM is required for burning Connect-IB for the rst time.

## GUIDs and MACs

The Connect-IB image contains the Node, Port and System GUIDs and Port MACs to be used by the card. To simplify GUIDs assignment, the mlxburn tool can derive the MACs and GUIDs from a single base GUID according to NVIDIA methodology:

```
Description: UID                  Number   Step Port1 GUID:  base 8 1 Port2 GUID:  base + 8 8 1 Port1 MAC:   guid2mac1(base) 8 1 Port2 MAC:   guid2mac(base + 8 ) 8 1
```

Note: guid2mac(guid) is (((guid &gt;&gt; 16) &amp; 0x000000) | (guid &amp; 0x) ). Meaning, remove the 2 middle bytes of an 8 bytes GUID to generate a 6 bytes MAC.

## PCI Vital Product Data (VPD)

The VPD information is returned by the rmware upon VPD access from the PCI conguration header.

- The vpd\_ro le last 3 bytes are the vpd\_rw tag-id and length
- The size of the vpd\_r le (including the above 3 bytes) should be a multiple of 4

## Burning a New Connect-IB Device

The VPD and GUIDs are stored in the last sector on ash that can be set as Write protected after the initial rmware burn.

## Method 1: Generating Firmware with Specic GUIDs and Burning on the Flash

1. 1.Generate the initial image with the correct GUIDs and VPD for the specic device, using the mlxburn tool. The generated image occupies full ash size.
2. Disable the Write protection.
3. Burn the entire ash, using the int tool.
4. Set Write protection on the last sector, using mstint:

```
# mlxburn -fw FW/fw-ConnectIB.mlx -c FW/MCB194A-FCA_A1.ini -
```

```
wrimage fw-ConnectIB-MCB194A-FCA_A1.bin -base_guid 0x0002c903002ef500 -vpd_r_file ./vpd_r_data.bin
```

```
# flint -d /dev/mst/mt511_pciconf0 -ocr hw set Flash0.WriteProtected=Disabled
```

```
# flint -d /dev/mst/mt511_pciconf0 -i ./fw-ConnectIB-MCB194A-
```

```
FCA_A1.bin -ocr -ignore_dev_data -allow_psid_change -nofs -yes burn
```

For devices using Winbond ash:

```
# flint -d /dev/mst/mt511_pciconf0 -ocr hw set
```

```
Flash0.WriteProtected=Top, 1 -SubSectors
```

5. Enable ash quad SPI IO operations.

```
# flint -d /dev/mst/mt511_pciconf0 -ocr hw set QuadEn= 1
```

## Method 2: Generating Firmware Image with Blank GUIDs, Burning and Setting GUIDs on the Flash

1. Generate the initial image with VPD for the specic device, using the mlxburn tool. The generated image occupies full ash size.

```
# mlxburn -fw FW/fw-ConnectIB.mlx -c FW/MCB194A-FCA_A1.ini -
```

wrimage fw-ConnectIB-MCB194A-FCA\_A1.bin -vpd\_r\_file ./vpd\_r\_data.bin

2. Disable the Write protection.
3. Burn the entire ash.

```
# flint -d /dev/mst/mt511_pciconf0 -ocr hw set Flash0.WriteProtected=Disabled
```

```
# flint -d /dev/mst/mt5111_pciconf0 -i ./fw-ConnectIB-
```

```
MCB194A-FCA_A1.bin -ocr -ignore_dev_data -allow_psid_change -
```

```
nofs --yes burn
```

4. Set device manufacture GUIDs.

# flint -d /dev/mst/mt511\_pciconf0 -ocr -uid 0x0002c903002ef500 smg

5. Set device GUIDs.

# flint -d /dev/mst/mt511\_pciconf0 -ocr -uid 0x0002c903002ef500 sg

6. Set Write Protection on the last sector, using the mstint tool.

For devices using Winbond ash:

```
# flint -d /dev/mst/mt511_pciconf0 -ocr hw set
```

Flash0.WriteProtected=Top, 1 -SubSectors

7. Enable ash quad SPI IO operations:

# flint -d /dev/mst/mt511\_pciconf0 -ocr hw set QuadEn=

1. To view ash settings, run:

# flint -d /dev/mst/mt511\_pciconf0 -ocr hw query

2. To view assigned GUIDs, run:

```
1
```

```
# flint -d /dev/mst/mt511_pciconf0 -ocr q
```

3. To change a GUID after the initial burn, run:

```
# flint -d /dev/mst/mt4113_pciconf0 -ocr -uid 0x0002c903002ef500 sg
```

## ConnectX-4 onwards Adapter Cards Family

Upon rst time device burning, the GUIDs, MACs and VPD of the device are required to be set on the ash.

The sections below demonstrate two methods of burning a new ConnectX-4 onwards device in order to set these initial settings. Subsequent rmware updates will not change these settings.

<!-- image -->

- Note

int for OEM is required for burning ConnectX-4 onwards adapter cards family for the rst time.

For information regarding GUIDs, MACs and VPD, please refer to Accessing Remote InniBand Device by Direct Route MADs.

## Burning the ConnectX-4 onwards Adapter Cards Family

## Method 1: Generating Firmware with Specic GUIDs and MACs and Burning it on the Device

In order to burn a new device, follow the steps below:

1. Disable the Write protection.
2. Burn the entire ash.
3. Set Write protection
4. Enable ash quad SPI IO operations.

```
# flint -d /dev/mst/mt521_pciconf0 -ocr hw set Flash0.WriteProtected=Disabled
```

```
# flint -d /dev/mst/mt521_pciconf0 -i ./ fw-ConnectX4-MCX454_Ax.bin -ocr -ignore_dev_data - allow_psid_change -nofs --yes burn
```

```
# flint -d /dev/mst/mt521_pciconf0 -ocr hw set
```

```
Flash0.WriteProtected=Top, 8 -SubSectors
```

```
# flint -d /dev/mst/mt521_pciconf0 -ocr hw set QuadEn= 1
```

## Method 2: Generating Firmware Image with Blank GUIDs, Burning and Setting GUIDs on the Device

In order to burn a new device, follow the steps below:

1. Disable the Write protection.
2. Burn the entire ash.
3. Set device manufacture GUIDs and MACs.
4. Set device GUIDs and MACs.
5. Set Write protection on the last sector using int:

```
# flint -d /dev/mst/mt521_pciconf0 -ocr hw set Flash0.WriteProtected=Disabled
```

```
# flint -d /dev/mst/mt521_pciconf0 -i ./ fw- ConnectX4-MCX454_Ax.bin -ocr -ignore_dev_data - allow_psid_change -nofs --yes burn
```

```
# flint -d /dev/mst/mt521_pciconf0 -ocr -guid 0xe41d2d0300570fc0 -mac 0x0000e41d2d570fc0 smg
```

```
# flint -d /dev/mst/mt521_pciconf0 -ocr -guid 0xe41d2d0300570fc0 -mac 0x0000e41d2d570fc0 sg
```

```
# flint -d /dev/mst/mt521_pciconf0 -ocr hw set
```

```
Flash0.WriteProtected=Top, 8 -SubSectors
```

## Note

The command may vary based on the Flash type used.

Protection\_type can be :

- 1- Top,8-SubSectors, if it is in [W25QxxBV]
- 2- Top,1-Sectors, if it is in [MX25L16xxx, N25Q0XX, IS25LPxxx, S25FL256L, MX25Lxxx, W25Qxxx, MX25Uxxx]
6. Enable ash quad SPI IO operations.

# flint -d /dev/mst/mt521\_pciconf0 -ocr hw set QuadEn= 1

1. To view ash settings:

# flint -d /dev/mst/mt521\_pciconf0 -ocr hw query

2. To view assigned GUIDs:
3. To change a GUID after the initial burn:
4. To change a MAC after the initial burn:

```
# flint -d /dev/mst/mt521_pciconf0 -ocr
```

```
# flint -d /dev/mst/mt4115_pciconf0 -ocr -guid 0xe41d2d0300570fc0 sg
```

```
# flint -d /dev/mst/mt4115_pciconf0 -ocr -mac 0x0000e41d2d570fc0 sg
```

5. To change a GUID and derive MAC from it after the initial burn, run:

```
# flint -d /dev/mst/mt4115_pciconf0 -ocr -uid 0xe41d2d0300570fc0 sg
```

## Spectrum or Switch-IB 2 Switch Systems

Upon rst time ash burning, the GUIDs and VPD of the device are required to be set on the ash. The sections below demonstrate two methods of burning a new device in order to set these initial settings. Subsequent rmware updates will not change these settings.

<!-- image -->

- Note

int for OEM is required for burning Spectrum/Switch-IB 2 for the rst time.

For information regarding GUIDs, MACs and VPD, please refer to Accessing Remote InniBand Device by Direct Route MADs.

## Burning the Spectrum/Switch-IB 2 Device

## Method 1: Generating Firmware with Specic GUIDs and MACs and Burning it on Device

In order to burn a new Spectrum/Switch-IB 2 device, follow the steps below:

1. Generate the initial image with the correct GUIDs and VPD for the specic device using the mlxburn tool. The generated image occupies full ash size.
2. Disable Write protection.

```
# mlxburn -fw FW/fw-Spectrum.mlx -c FW/MCB194A-FCA_A1.ini -
```

```
wrimage fw-Spectrum-MCB194A- FCA_A1.bin -base_guid 0x0002c903002ef500 -base_mac 0x02c90ef500 -vpd_r_file ./vpd_r_data.bin
```

# flint -d /dev/mst/mt585\_pciconf0 -

```
override_cache_replacement hw set Flash0.WriteProtected=Disabled
```

3. Burn the entire ash.

```
# flint -d /dev/mst/mt585_pciconf0 -i ./fw-Spectrum-MCB194A-
```

FCA\_A1.bin -override\_cache\_re- placement -ignore\_dev\_data -nofs -allow\_psid\_change -y b

4. Set Write protection.
5. Enable ash quad SPI IO operations.

```
# flint -d /dev/mst/mt585_pciconf0 -override_cache_replacement hw set Flash0.WriteProtected=Top, 8 -SubSectors
```

```
# flint -d /dev/mst/mt585_pciconf0 -override_cache_replacement hw set QuadEn=
```

```
1
```

## Method 2: Generating a Firmware Image with Blank GUIDs, Burning and Setting GUIDs on the Device

In order to burn a new Spectrum/Switch-IB 2 device, follow the steps below:

1. Generate the initial image VPD for the specic device using the mlxburn tool. The generated image occupies full ash size.
2. Disable Write protection.
3. Burn the entire ash using the int tool.
4. Set device manufacture GUIDs and MACs.

```
# mlxburn -fw FW/fw-Spectrum.mlx -c FW/MCB194A-FCA_A1.ini -
```

```
wrimage fw-Spectrum-MCB194A- FCA_A1.bin -vpd_r_file ./vpd_r_data.bin
```

```
# flint -d /dev/mst/mt585_pciconf0 -
```

```
override_cache_replacement hw set Flash0.WriteProtected=Disabled
```

```
# flint -d /dev/mst/mt585_pciconf0 -i ./fw-Spectrum-MCB194A-FCA_A1.bin -ocr -ignore_dev_data -nofs -allow_psid_change -y b
```

```
# flint -d /dev/mst/mt585_pciconf0 -ocr -guid 0xe41d2d0300570fc0 -mac 0x0000e41d2d570fc0 smg
```

5. Set device GUIDs and MACs.
6. Set Write protection on the last sector.
7. Enable ash quad SPI IO operations.

```
# flint -d /dev/mst/mt585_pciconf0 -ocr -guid 0xe41d2d0300570fc0 -mac 0x0000e41d2d570fc0 sg
```

```
# flint -d /dev/mst/mt585_pciconf0 -ocr hw set Flash0.WriteProtected=Top, 8 -SubSectors
```

# flint -d /dev/mst/mt585\_pciconf0 -ocr hw set QuadEn=

1. To view ash settings:
2. To view assigned GUIDs:
3. To change a GUID after the initial burn:

```
# flint -d /dev/mst/mt53000_pciconf0 -ocr hw query
```

```
# flint -d /dev/mst/mt53000_pciconf0 -ocr q
```

```
1
```

```
# flint -d /dev/mst/mt53000_pciconf0 -ocr -guid 0xe41d2d0300570fc0 sg
```

4. To change a MAC after the initial burn:
5. To change a GUID and derive MAC from it after the initial burn, run:

```
# flint -d /dev/mst/mt53000_pciconf0 -ocr -mac 0x0000e41d2d570fc0 sg
```

```
# flint -d /dev/mst/mt53000_pciconf0 -ocr -uid 0xe41d2d0300570fc0 sg
```

## Switch-IB Switch System

Upon rst time ash burning, the GUIDs and VPD of the device are required to be set on the ash.

The sections below demonstrate two methods of burning a new Switch-IB device in order to set these initial settings. Subsequent rmware updates will not change these settings.

- Note

int for OEM is required for burning Switch-IB for the rst time.

For information regarding GUIDs, MACs and VPD, please refer to Accessing Remote InniBand Device by Direct Route MADs.

## Burning the Switch-IB Device

The examples below are for managed switches. For unmanaged switches, connect an MTUSB adapter (see MTUSB-1 USB to I2C Adapter) to the device and use the appropriate mst device (/dev/mst/mtusb…).

## Method 1: Generating Firmware with Specic GUIDs and Burning it on the Flash

In order to burn a new Switch-IB device, follow the steps below:

1. Generate the initial image with the correct GUIDs and VPD for the specic device using the mlxburn tool. The generated image occupies full ash size.
2. Disable the Write protection.
3. Burn the entire ash.
4. Set Write protection.

```
# mlxburn -fw FW/fw-SwitchIB.mlx -c FW/MSB7700-E_Ax.ini wrimage fw-SwitchIB-MSB7700-E_Ax.bin -base_guid 0x0002c903002ef500 -vpd_r_file ./vpd_r_data.bin
```

```
# flint -d /dev/mst/mt583_pciconf0 -ocr hw set Flash0.WriteProtected=Disabled # flint -d /dev/mst/mt583_pciconf0 -ocr hw set Flash1.WriteProtected=Disabled
```

```
# flint -d /dev/mst/mt583_pciconf0 -i ./ fw-SwitchIB-MSB7700-
```

```
E_Ax.bin - ocr -ignore_dev_data -allow_psid_change -nofs -yes burn
```

```
# flint -d /dev/mst/mt583_pciconf0 -ocr hw set
```

```
Flash0.WriteProtected=Top, 2 -SubSectors
```

5. Enable ash quad SPI IO operations.

```
# flint -d /dev/mst/mt583_pciconf0 -ocr hw set QuadEn= 1
```

## Method 2: Generating Firmware Image with Blank GUIDs, Burning and Setting GUIDs on the Flash

In order to burn a new Switch-IB device, follow the steps below:

1. Generate the initial image VPD for the specic device using the mlxburn tool. The generated image occupies full ash size.
2. Disable the Write protection.
3. Burn the entire ash.

```
# mlxburn -fw FW/fw-SwitchIB.mlx -c FW/MSB7700-E_Ax.ini -
```

```
wrimage fw-SwitchIB-MSB7700-E_Ax.bin -vpd_r_file ./vpd_r_data.bin
```

```
# flint -d /dev/mst/mt583_pciconf0 -ocr hw set Flash0.WritePro-tected=Disabled # flint -d /dev/mst/mt583_pciconf0 -ocr hw set Flash1.WritePro-tected=Disabled
```

```
# flint -d /dev/mst/mt583_pciconf0 -i ./ fw-SwitchIB-MSB7700-
```

```
E_Ax.bin - ocr -ignore_dev_data -allow_psid_change -nofs -yes burn
```

4. Set device manufacture GUIDs.
5. Set device GUIDs.
6. Set Write protection.
7. Enable ash quad SPI IO operations.
1. To view ash settings:

```
# flint -d /dev/mst/mt583_pciconf0 -ocr -uid 0x0002c903002ef500 smg
```

```
# flint -d /dev/mst/mt583_pciconf0 -ocr -uid 0x0002c903002ef500 sg
```

```
# flint -d /dev/mst/mt583_pciconf0 -ocr hw set # flint -d /dev/mst/mt583_pciconf0 -ocr hw set
```

```
Flash0.WriteProtected=Top, 2 -SubSectors Flash1.WriteProtected=Top, 1 -SubSectors
```

```
# flint -d /dev/mst/mt583_pciconf0 -ocr hw set QuadEn= 1
```

```
# flint -d /dev/mst/mt583_pciconf0 -ocr hw query
```

2. To view assigned GUIDs:
3. To change a GUID after the initial burn:

```
# flint -d /dev/mst/mt583_pciconf0 -ocr q
```

```
# flint -d /dev/mst/mt52000_pciconf0 -ocr -uid 0x0002c903002ef500 sg
```

## Generating Firmware Secure and NV LifeCycle Congurations Files

## Create Forbidden Versions Binary File

The int "set\_forbidden\_versions" command takes as a parameter the binary le that contains the forbidden versions. To create this le easily you can use the mlxcong "xml2bin" command. The forbidden versions conguration is found in the mlxcong database.

1. Run mlxcong "gen\_tlvs\_le".
2. Choose "nv\_forbidden\_versions".
3. Generate XML template using mlxcong "gen\_xml\_template".
4. Set values for the parameters in the XML template.

You can set up to 32 forbidden versions. mlxcong requires all the parameters in the XML template to have values, so in case you want to ll only one forbidden version you have to set the other 31 parameters to zero, you can do that by using index range as follows:

<!-- image -->

5. Run the xml2bin command to generate the binary le.

## Create Tokens for Secure Firmware and NV LifeCycle

mlxcong can be used to generate CS tokens, debug tokens and NV LifeCycle conguration les and apply it on your device.

To create the tokens:

1. Generate XML template that contains the necessary congurations for the token.

The XML template must have only one token conguration. The current available token congurations are: debug token, challenge based debug token, customer token, challenge based customer token and MLNX ID token.

The XML must also have the file\_applicable\_to conguration for all devices and an additional conguration which is device dependent:

```
1. For cables include the
```

- file\_device\_unique conguration.
2. For other devices include the file\_mac\_addr\_list conguration.
2. Generate a binary le that can be applied to the device using the mlxcong create\_conf command.

## Updating Firmware Using ethtool/devlink and .mfa2 File

In order to ash the rmware on the device using ethtool, you need to prepare a .mfa2 rmware le using the mlxarchive tool - see mlxarchive - Binary Files Compression Tool.

Note that mlxarchive requires installing MFT with --oem option.

## To perform rmware upgrade using ethtool/devlink, follow the steps below:

<!-- image -->

1. Run the mlxarchive tool to generate the .mfa2 le (the following example assumes MFA2 v1.1.1).
2. Obtain the interface name of the adapter for which you wish to update rmware. For example, you can use ifconfig -a.

```
# mlxarchive -v 1.1 . 1 --bins-dir <source binaries directory> -out-file /lib/firmware/<file_name>.mfa2
```

```
# ifconfig -a ... p5p1: flags= 4099 <UP,BROADCAST,MULTICAST>  mtu 1500 ether ec:0d:9a: 48 :af:2a  txqueuelen 1000 (Ethernet) RX packets 0 bytes 0 ( 0.0 B) RX errors 0 dropped 0 overruns 0 frame 0 TX packets 0 bytes 0 ( 0.0 B) TX errors 0 dropped 0 overruns 0 carrier 0 collisions 0 p5p2: flags= 4099 <UP,BROADCAST,MULTICAST>  mtu 1500 ether ec:0d:9a: 48 :af:2b  txqueuelen 1000 (Ethernet) RX packets 0 bytes 0 ( 0.0 B) RX errors 0 dropped 0 overruns 0 frame 0 TX packets 0 bytes 0 ( 0.0 B) TX errors 0 dropped 0 overruns 0 carrier 0 collisions 0 ...
```

3. Burn the rmware using the .mfa2 image with ethtool/devlink. Please use the .mfa2 le path relative to /lib/rmware.

## ethtool command:

```
# ethtool -f < interface name> <file_name>.mfa2
```

## devlink command:

```
$ devlink dev flash <dev> file <file_name>.mfa2
```

4. Query the adapter to verify that the new rmware version has been loaded following.

```
# mst start # mst status -v MST modules: ------------MST PCI module loaded MST PCI configuration module loaded PCI devices: ------------DEVICE_TYPE             MST                           PCI RDMA            NET                       NUMA ConnectX5(rev: 0 )        /dev/mst/mt4119_pciconf0. 1 05 : 00.1 mlx5_3          net-p5p2 0 ConnectX5(rev: 0 )        /dev/mst/mt4119_pciconf0 05 : 00.0 mlx5_2          net-p5p1 0 ... # # flint -d /dev/mst/mt4119_pciconf0 q
```

Image type:            FS4FW Version: 16.25 . 1042 FW Version(Running): 16.25 . 1020 FW Release Date: 30.4 . 2019 Product Version: 16.25 . 1020 Rom Info: type=UEFI version= 14.18 . 19 cpu=AMD64 type=PXE version= 3.5 . 701 cpu=AMD64 Description: UID GuidsNumber Base GUID: ec0d9a030048af2a 4 Base MAC: ec0d9a48af2a 4 Image VSD: N/A Device VSD: N/A PSID: MT\_0000000080 Security Attributes: N/A

5. For the rmware update to take eect, you need to either reboot the server or run:
6. Validate the rmware update by a query.

```
# mlxfwreset -d /dev/mst/mt4119_pciconf0 -y r
```

## Using mst:

# mst start

# flint -d /dev/mst/mt4119\_pciconf0 q Image type:            FS4 FW Version: 16.25 . 1042 FW Release Date: 15.5 . 2019 Product Version: 16.25 . 1042 Rom Info:              type=UEFI version= 14.18 . 19 cpu=AMD64 type=PXE version= 3.5 . 701 cpu=AMD64 Description:           UID                GuidsNumber Base GUID:             ec0d9a030048af2a 4 Base MAC:              ec0d9a48af2a 4 Image VSD:             N/A Device VSD:            N/A PSID:                  MT\_0000000080 Security Attributes:   N/A

## Using devlink:

```
$ devlink dev info <dev> pci/ 0000 : 05 : 00.0 : driver mlx5_core versions: running: fw.version 16.23 . 1000
```

```
fixed: fw.psid MT_0000000080 stored: fw.version 16.25 . 1042
```

## Document Revision History

## Release Notes Revision History

## MFT Release Notes Change Log History

| Component/ Tool   | Description                                                                                                                                                                         | Operati ng System   |
|-------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
| Rev. 4.29.0       | Rev. 4.29.0                                                                                                                                                                         | Rev. 4.29.0         |
| General           | Added a warning message before deprecating the support for OpenSSL engine in the next release.                                                                                      | All                 |
| int               | Added support to print new INI version eld.                                                                                                                                         |                     |
| mlxtokengenerator | Added support for challenge data from blob le instead of device. Example of use: "mlxtokengenerator -b <challenge_blob.bin> -k CRCS -t switch -o /tmp/crcs_token.xml generate_token |                     |
| Rev. 4.28         | Rev. 4.28                                                                                                                                                                           | Rev. 4.28           |
| General           | Added support for int query to display the port GUID, node GUID, system GUID, and allocated GUID for devices that are part of a multi-asic system.                                  | All                 |
| General           | Expanded the MCC register to include more informative error messages which are relevant for module upgrade ows.                                                                     | All                 |
| General           | Upgraded full OS.                                                                                                                                                                   | All                 |
| General           | Added support for new ag "-s" which allows the user to determine which I2C secondary address to use when running mget_temp tool                                                     | All                 |

| Component/ Tool   | Description                                                                                                                                                                                                                         | Operati ng System   |
|-------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
|                   | Added an error message stating that the image/device is encrypting and breaking the ow.                                                                                                                                             | All                 |
|                   | Added support in mlxtrace and fwtrace tools to read events in ArcusE.                                                                                                                                                               | All                 |
| mlxlink           | Disabled physical state in optic cables.                                                                                                                                                                                            | All                 |
| mlxfwreset        | The mlxfwreset tool might fail when using PPC64LE on the RH 8.7 operating system.                                                                                                                                                   | All                 |
| mlxfwreset        | Changed the default rmware reset to level 3 from level 4 for PCIe devices. To load new congurations, either execute mlxfwreset level 4 or initiate a cold boot.                                                                     | All                 |
| Rev. 4.27.0-83    | Rev. 4.27.0-83                                                                                                                                                                                                                      | Rev. 4.27.0-83      |
| General           | When using the TACACS protocol to check scripts that are being run during login, the MFT auto-completion generation is activated. The auto-complete les are now available in a separate package, which is an optional installation. | All                 |
| General           | Added int support for querying and upgrading rmware on new modules of part number MMA4Z00- NS.                                                                                                                                      | All                 |
| mlxlink           | Added mlxlink support for read/write/dump actions via direct EEPROM. This is a Beta level support feature that is currently limited to IEI le-systems.                                                                              | All                 |
| Rev. 4.26.1       | Rev. 4.26.1                                                                                                                                                                                                                         | Rev. 4.26.1         |
| Bug Fixes         | See MFT Bug Fixes History.                                                                                                                                                                                                          | All                 |
| Rev. 4.26         | Rev. 4.26                                                                                                                                                                                                                           | Rev. 4.26           |
| mlxcong           | Removed the --read_only ag from the mlxcong tool.                                                                                                                                                                                   |                     |
| General           | Added support for an additional ash type - Winbond Part No. W25Q256JVFIQ.                                                                                                                                                           | All                 |
| General           | Removed dependency on Boost library.                                                                                                                                                                                                | All                 |

| Component/ Tool   | Description                                                                                                                                                                                                                                                                                                                           | Operati ng System   |
|-------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
| General           | Added support for VPATH builds (see https://www.gnu.org/software/automake/manual/html_n ode/VPATH-Builds.html).                                                                                                                                                                                                                       | All                 |
| General           | The descriptors for DEB/RPM packages are now congured to include two additional tools: mstreg and mstlink. This results in the addition of build-time dependencies on libexpat1-dev and liblzma-dev .                                                                                                                                 | All                 |
| Rev. 4.25.1       |                                                                                                                                                                                                                                                                                                                                       |                     |
| mlxfwreset        | Added a query for the last reboot. The " mlxfwreset -d <> q " command now shows the cause for the last reboot, and the number of clock cycles since the last cold reset.                                                                                                                                                              | All                 |
| mlxcong           | Added a priority eld to the XML header of each TLV in the mlxcong xml le. The priority possible values are "MLNX", "OEM" and "USER".                                                                                                                                                                                                  | All                 |
| Rev. 4.25.0       |                                                                                                                                                                                                                                                                                                                                       |                     |
| General           | Added MFT package for WinPE running on Arm64 (aarch64) processors.                                                                                                                                                                                                                                                                    | All                 |
| General           | Added Sha256 signature to MFT RPM packages in order to allow installation on FIPS (Federal Information Processing Standard) enabled systems.                                                                                                                                                                                          | All                 |
| mlxcong           | Added --read_only as a new ag to the mlxcong tool. When a query with this ag is enabled, the user is able to see read_only paramters. These parameters are marked with 'RO' in the query.                                                                                                                                             | All                 |
| mlxfwreset        | Added support for DGX H100 device reset. All DGX H100 devices reset requests are handled by the mlxfwreset tool. When one of the DGX H100 devices is provided, the tool proceeds to reset all the devices accordingly. As the nal step in the reset process, a reboot command is executed, resulting in a reboot of the entire setup. | All                 |
| mlxlink           | Added SNR (signal-noise ratio) for the media and host sides of active\optical NDR modules.                                                                                                                                                                                                                                            | All                 |

| Component/ Tool   | Description                                                                                                                                                                                      | Operati ng System   |
|-------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
| mlxdpa            | mlxdpa was added the ability to create and sign containers for the addition and removal of certicates.                                                                                           | All                 |
| mlxdump           | Starting from this release, the fsdump mode of the mlxdump tool is deprecated. Support will be provided by November 2023. Please use resource-dump with the appropriate segment instead          | All                 |
| Rev. 4.24.0       | Rev. 4.24.0                                                                                                                                                                                      | Rev. 4.24.0         |
| mlxlink           | Updated the show_module command output to display RX and TX power in a higher resolution.                                                                                                        | All                 |
| mlxlink           | Updated the show_module command output to display new module information elds - Round Trip Latency, Intra-ASIC Latency and Module Datapath Latency.                                              | All                 |
| General           | Added support for Microsoft CBL-Mariner Linux Operating System.                                                                                                                                  | All                 |
| General           | Added a new ag, [--skip_driver] , to allow control of the stop/start driver functionality in reset ow.                                                                                           | All                 |
| fwtrace           | Added fwtrace the ability to detect when a token is applied, and work in relevant mode (instead of constantly working in Secure Mode).                                                           | All                 |
| Rev. 4.23.0       | Rev. 4.23.0                                                                                                                                                                                      | Rev. 4.23.0         |
| General           | This release contains reliability improvements and security hardening enhancements. NVIDIA recommends upgrading your software and tools to this release to improve the security and reliability. | All                 |
| fwtrace           | Added a ag to fwtrace allowing to set the rmware log delay along with the mask and log level.                                                                                                    | All                 |
| Flint             | Flint now supports CDB rmware update procedure for CMIS compliant cables.                                                                                                                        | All                 |
| General           | NVIDIA rmware tools package now supports discovery and communication of InniBand devices on FreeBSD Operating Systems. Please note that this feature is dependent on OFED ibutils package.       | All                 |

| Component/ Tool   | Description                                                                                                                                                                                                             | Operati ng System   |
|-------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
| General           | Updated the supported rmware versions. For the updated version see Supported Adapter Cards Firmware Versions.                                                                                                           | All                 |
| Bug Fixes         | See Bug Fixes.                                                                                                                                                                                                          | All                 |
| Rev. 4.22.1       | Rev. 4.22.1                                                                                                                                                                                                             | Rev. 4.22.1         |
| Bug Fixes         | See Bug Fixes.                                                                                                                                                                                                          | All                 |
| Rev. 4.22.0       | Rev. 4.22.0                                                                                                                                                                                                             | Rev. 4.22.0         |
| mlxfwreset        | Added to mlxfwreset the capability to support software reset for switches. Note: There is no reset support over IB.                                                                                                     | All                 |
| mlxlink           | Added support for error injection over PCI links.                                                                                                                                                                       | All                 |
| NNT driver        | Created a new NNT (NVIDIA Networking Tools) driver for MFT and MSTFlint. The driver's source code is exposed in GitHub: https://github.com/Mellanox/NNT-Linux- driver/tree/main_devel                                   | Linux               |
| Cables            | Added a setting that allows cable burning only via the primary ConnectX-7 adapter card in a setup with multiple ConnectX-7 cards. The error message "LinkX burn is not supported by secondary" will appear accordingly. | All                 |
| Cables            | Added DDM information support for QSFP_CMIS cables.                                                                                                                                                                     | All                 |
| mlxlink           | Removed the "Link Down" eld from the BER collect in mlxlink for EDR devices.                                                                                                                                            | All                 |
| mlxlink           | Added "show eye" information with the (--show_eye) command for the PCIe links in Gen-1 and Gen-2 PCIe setups.                                                                                                           | All                 |
| Bug Fixes         | See Bug Fixes.                                                                                                                                                                                                          | All                 |
| Rev. 4.21.0       | Rev. 4.21.0                                                                                                                                                                                                             | Rev. 4.21.0         |
| mlxburn           | Added support for mlxburn on ESXi OSes with Python version >= 3.6.                                                                                                                                                      | All                 |
| mlxfwreset        | For some conguration changes done using mlxcong, PCI rescan by the user is required. In this case, mlxfwreset will print the following warning message:                                                                 | All                 |

| Component/ Tool   | Description                                                                                                                                                                                                                                                                                     | Operati ng System   |
|-------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
|                   | "-W- PCI rescan is required after device reset."                                                                                                                                                                                                                                                |                     |
| int               | Querying Vendor Specic Firmware Information from an Nvidia AOC / Transceiver Querying a rmware cable transceiver is now done using the "int" tool. In case the Vendor Specic query command is not supported by the rmware, the CMIS standard query implemented by the rmware will be performed. | All                 |
| resourceparse     | resourceparse will present the union elds according to the selector. Unions that do not have a selector, will be presented with all the elds as before.                                                                                                                                         | All                 |
| resourcedump      | resourcedump performance enhancement. resourcedump tool now runs ~10X faster in mem mode with output to binary le.                                                                                                                                                                              | All                 |
| resourcedump      | Updated the "--virtual-hca-id" value output to be in a hexadecimal format.                                                                                                                                                                                                                      | All                 |
| mlxlink           | Removed irrelevant "eye" info elds in the output of the "show eye" command for PCIe links.                                                                                                                                                                                                      | All                 |
| mlxlink           | Removed the device status eld from the PCIe info section.                                                                                                                                                                                                                                       | All                 |
| mlxlink           | Re-formatted the serdes Tx parameter layout in the "show_sedes_tx" command.                                                                                                                                                                                                                     | All                 |
| mlxlink           | Added support for "show_eye" command for ConnectX-7 over PCIe links.                                                                                                                                                                                                                            | All                 |
| fwtrace           | Over-all fwtrace redesign to support new FW traces on Multi-Chip-Module (MCM) chips. Additionally, we added support for phy_uc and APU events. For further information, see fwtrace Utility.                                                                                                    | All                 |
| mstdump           | Added an optional parameter of the CSV path (-c &#124; --csv) which loads the DB from the provided path instead of the default one.                                                                                                                                                             | All                 |
| Bug Fixes         | See Bug Fixes.                                                                                                                                                                                                                                                                                  | All                 |
| Rev. 4.20.1       | Rev. 4.20.1                                                                                                                                                                                                                                                                                     | Rev. 4.20.1         |

| Component/ Tool   | Description                                                                                                                                        | Operati ng System   |
|-------------------|----------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
| All               | This version does not include changes related to MFT. The MFT version was changed to support a new ConnectX-7 rmware version.                      | All                 |
| Rev. 4.20.0       | Rev. 4.20.0                                                                                                                                        | Rev. 4.20.0         |
| All               | Added support for NVIDIA ConnectX-7 adapter cards.                                                                                                 | All                 |
| int               | int cable/transceivers burning commands provide now validation and extract version from the image les.                                             | All                 |
| mlxcong           | mlxcong enables the users to apply token via MTUSB connected device.                                                                               | All                 |
| resourcedump      | Memory-Mode, data eld is now transferred via memory instead of the resource-dump register. For further information, see resourcedump Utility       | All                 |
| mlxprivhost       | Added a new ag to query all hosts status from the embedded Arm side for Multi-host systems. For further information, see mlxprivhost.              | All                 |
| mlxlink           | Added support for the PRBS test mode of Active/Optical CMIS modules. For further information, see the Module PRBS test mode section.               | All                 |
| mlxlink           | Added support for additional conguration ags of the module control parameters. For further information, see the Module control parameters section. | All                 |
| mlxlink           | Modied the output of the PCIe link information, removed the device status led.                                                                     | All                 |
| I 2 C Access      | Now the user can determine the I2C address to use for debug tools based on DevID.                                                                  | All                 |
| LinkX Tokens      | Added support for creating and applying LinkX tokens on IB devices.                                                                                | All                 |
| Flash Support     | Added additional Flash support for ConnectX-4 Lx and ConnectX-5 adapter cards                                                                      | All                 |
| MFT Running       | MFT tools can now run in parallel both on a docker and on a on Host.                                                                               | All                 |

| Component/ Tool   | Description                                                                                                                                                                                                                                                           | Operati ng System   |
|-------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
| Bug Fixes         | See Bug Fixes.                                                                                                                                                                                                                                                        | All                 |
| Rev. 4.18.1       | Rev. 4.18.1                                                                                                                                                                                                                                                           |                     |
| mlxlink           | Added support for new FEC modes. For further information, see the help menu.                                                                                                                                                                                          | All                 |
| mlxlink           | Added the option to control with the Tx parameter override while conguring the serdes Tx parameters. For further information, see the help menu.                                                                                                                      | All                 |
| mlxlink           | Added support for NVIDIA Quantum-2 port access. For further information, see Tool Usage on NVIDIA Quantum-2 NDR Switch Systems.                                                                                                                                       | All                 |
| Bug Fixes         | See Bug Fixes.                                                                                                                                                                                                                                                        | All                 |
| Rev. 4.18.0       | Rev. 4.18.0                                                                                                                                                                                                                                                           | Rev. 4.18.0         |
| Python 2.x        | Python 2.x is now end-of-life and no longer supported by MFT. To use the latest and up-to-date MFT tools, we recommend you use Python 3.x.                                                                                                                            | All                 |
| int               | When downgrading to a rmware version that does not support the ash type of the device, int will present the user a clear error of such scenario.                                                                                                                      | All                 |
| mlxfwreset        | Added a new reset-type ("NIC only reset") to mlxfwreset which is applicable only to SmartNIC devices. The new reset-type is also the new default for SmartNIC devices. In case of reset-type is set to "NIC only reset", mlxfwreset will not reset the internal host. | All                 |
| mlxlink           | Added support for mlxlink on Windows Arm64 architecture. For further information, see mlxlink Utility section.                                                                                                                                                        | Windo ws            |
| mlxlink           | Added support for new PRBS TX/RX patterns (--tx_prbs <tx_prbs_mode> & --rx_prbs <rx_prbs_mode>). For further information, see mlxlink Utility section.                                                                                                                | All                 |
| mlxlink           | Added new show counters for 16nm devices. To see them run the "show_counter" command.                                                                                                                                                                                 | All                 |

| Component/ Tool                 | Description                                                                                                                                   | Operati ng System   |
|---------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
| mlxlink                         | Extended the list of the cable information received for 16nm devices when running the "show_module" command.                                  | All                 |
| mlxlink                         | Extended the information collection for 7nm and 16nm devices. See "--amber_collect" ag. For further information, see mlxlink Utility section. | All                 |
| mlxlink                         | Extended the list of the cable information (LOL, LOS, FSM, and module status) for CMIS when running the "show_module" command.                | All                 |
| mlxlink                         | Added support for InniBand operations in the mlxlink tool. Now HCA devices can be accessed via the InniBand protocol.                         | All                 |
| MADs                            | MFT tools will now use class 0xA instead of class 9 for CongSpaceAccess MADs.                                                                 | All                 |
| Arm Support                     | Added support for arm64 architecture to the WinMFT package.                                                                                   | Windo ws            |
| ESXiO                           | MFT in now supported on NVDIA BlueField (Arm) in VMware ESXiO environments.                                                                   | All                 |
| Vendor Specic Key Security      | Added support for Vendor Specic Key Security. Vendor Specic Keys are an authentication mechanism for using GMP MADs.                          | All                 |
| Bug Fixes                       | See Bug Fixes.                                                                                                                                | All                 |
| Rev. 4.17.0                     | Rev. 4.17.0                                                                                                                                   | Rev. 4.17.0         |
| Anti-rollback Protection        | Enabled Anti-rollback protection to prevent old vulnerable rmware versions from being ashed to the device.                                    | All                 |
| DSFP Modules                    | Added support for DSFP modules in mlxlink.                                                                                                    | All                 |
| ESXi, VMware Certication        | Downloadable ESXi les in MFT v4.17.0 are now certied by VMware.                                                                               | ESXi                |
| Remote mst Device Cable Support | Remote mst device now supports cable devices. The remote cables will be shown on the mst status and can be accessed via the mlxcables tool.   | All                 |

| Component/ Tool                            | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | Operati ng System   |
|--------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
| Parallel Firmware Burning in (DMA Burning) | Added support for parallel rmware burning. Although DMA burning is supported in Virtual Machines as well, burning in such scenarios might be slower than on Physical Machines. Note: If the NIC driver is unloaded, burning via DMA is unsupported (due to BME is unset), regular burn ow will be executed instead and the following warning will be given: -W- DMA burning is not supported due to BME is unset (Bus Master Enable) . Note: To support DMA, load both MFT and the driver (e.g., MLNX_OFED) by running the "mst start" and the '/etc/init.d/openibd start' commands. Note: This capability is supported in 5th Generation devices only. | Linux / FreeBS D    |
| mlx_fpga                                   | The mlx_fpga utility will be deprecated as of MFT v4.18.0.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | All                 |
| Bug Fixes                                  | See Bug Fixes.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | All                 |
| Rev. 4.16.3                                | Rev. 4.16.3                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | Rev. 4.16.3         |
| mlxlink                                    | Added support for Rs FEC Histogram Counters in mlxlink. The result is divided to bins. Each bin holds a dierent number of errored bit within the FEC protected block. For further information, see mlxlink.                                                                                                                                                                                                                                                                                                                                                                                                                                             | All                 |
| MKey                                       | [Beta] Added support for Mkey. The MKEY eld is used to authenticate SMP communication. Note: Mkey feature will work only with LID device.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               | Linux               |
| Bug Fixes                                  | See Bug Fixes.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | All                 |
| Rev. 4.16.1                                | Rev. 4.16.1                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | Rev. 4.16.1         |
| Bug Fixes                                  | See Bug Fixes.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          | All                 |
| Rev. 4.16.0                                | Rev. 4.16.0                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | Rev. 4.16.0         |
| Cable Firmware Burning                     | [Beta] Added support for LinkX module burning via MFT toolset. The new capability enables direct rmware burning from the internal ash storage to reduce the                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | All                 |

| Component/ Tool   | Description                                                                                                                                                                                           | Operati ng System   |
|-------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
|                   | bandwidth and accelerate the burning process, including burning several modules at a time. For further information, see Cable Firmware Update (In- Field-Firmware-Update).                            |                     |
| MST Status        | The 'mst status -v' command will now report RDMA bond devices mapped correctly to the corresponding ETH bond devices. Note: Does not support RDMA Bonding for Socket Direct.                          | Linux               |
| mlxcong           | Added the following new conguration option in mlxcong to control the Physical link parameter on boot: DEFAULT, LEGACY and ADVANCED.                                                                   | All                 |
| stedump Utility   | The stedump tool is a packet simulator for host NIC steering solutions. The dump output of hardware steering is used for debugging and troubleshooting. For further information, see stedump Utility. | Linux               |
| mlxlink           | Enabled margin scan on Network links. For further information see mlxlink.                                                                                                                            | All                 |
| mlxlink           | Added PRBS TX/RX polarity inversion using the following ags: --invert_tx_polarity / -- invert_rx_polarity For further information see mlxlink.                                                        | All                 |
| mlxprivhost       | Enabled querying the current host conguration using the "q &#124; query" ag. For further information see mlxprivhost.                                                                                 | Linux               |
| mlxcong           | Now the user can get raw conguration using "get_raw" ag. For further information see mlxcong.                                                                                                         | All                 |
| General           | See Bug Fixes                                                                                                                                                                                         | All                 |
| Rev. 4.15.1       | Rev. 4.15.1                                                                                                                                                                                           | Rev. 4.15.1         |
| mlxlink           | Added support for PCIe eye grade scan. Note: This feature is at beta level for the network ports. Note: When using a Multi-host and a Socket Direct system, you must specify the the port or the DPN  | All                 |

| Component/ Tool   | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | Operati ng System   |
|-------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
|                   | (depth, pcie_index, node). The links can be shown using the "--show_links" ag on the PCIe port. For further information see mlxlink and Margin Scan for PCIe Link.                                                                                                                                                                                                                                                                                                                                 |                     |
| General           | See Bug Fixes                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      | All                 |
| Rev. 4.15.0       | Rev. 4.15.0                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        | Rev. 4.15.0         |
| Adapter Cards     | Added support for NVIDIA ConnectX-6 Lx adapter card.                                                                                                                                                                                                                                                                                                                                                                                                                                               | All                 |
| Adapter Cards     | Added support for NVIDIA BlueField-2 SmartNIC adapter card.                                                                                                                                                                                                                                                                                                                                                                                                                                        | All                 |
| mlxfwreset        | Enabled the driver and the rmware to synchronize the reset between all hosts using the mlxfwreset utility. This new capability can be run from one of the hosts instead of all of them. This capability can be activated by setting the new ag "--sync" to 1. Note: The new mlxfwreset sync capability (--sync) is available only if supported by the rmware and all the drivers on all the hosts. To check if this is supported, run the "query" command. For further information see mlxfwreset. | Linux, Multi- Host  |
| mlxfwreset        | Enabled running mxlfwreset from both the host and Arm while the NVIDIA BlueField SmartNIC is in isolated mode.                                                                                                                                                                                                                                                                                                                                                                                     | All                 |
| mlxfwreset        | Added a new error message when trying to run mlxfwreset on Windows OS and the PowerShell.exe is not installed on the machine. The error message is: "-E- PowerShell.exe is not installed. Please stop the driver manually and re-run the tool with --skip_driver."                                                                                                                                                                                                                                 | Windo ws            |
| mlxlink           | Enabled PRBS test mode for Multi-Host and host- management devices. Note: For Multi-Host devices, another interface should be maintained to enable the link back.                                                                                                                                                                                                                                                                                                                                  | All                 |
| mlxlink           | Enabled working with ports group mapping for NVIDIA Spectrum-2 and NVIDIA Quantum switches.                                                                                                                                                                                                                                                                                                                                                                                                        | All                 |

| Component/ Tool   | Description                                                                                                                                                                                                                                         | Operati ng System   |
|-------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
|                   | For further information see mlxlink.                                                                                                                                                                                                                |                     |
| mlxlink           | Added support for NVIDIA Spectrum-3 based switch systems.                                                                                                                                                                                           | All                 |
| mlxlink           | Added support for QSFP-DD and CMIS cables for mlxlink. For further information see mlxlink                                                                                                                                                          |                     |
| mlxreg            | Added new access registry keys.                                                                                                                                                                                                                     | All                 |
| General           | See Bug Fixes                                                                                                                                                                                                                                       | All                 |
| Rev. 4.14.4       |                                                                                                                                                                                                                                                     |                     |
| MTCR              | Added MTCR Python API to WinMFT package.                                                                                                                                                                                                            | Windo ws            |
| Rev. 4.14.2       |                                                                                                                                                                                                                                                     |                     |
| General           | Added support for arm64 architecture to Windows OS.                                                                                                                                                                                                 | Windo ws            |
| mlxlink           | Extended reading and writing the Serdes Transmit Parameters for ConnectX-6 and ConnectX-6 Dx adapter cards.                                                                                                                                         | All                 |
| mlxlink           | Added support to access the module information including reading the Digital Diagnostic info, dump EEPROM pages, read\write to specic module page. For further information, see the new cable ags and cable operations in .mlxlink Utility v4.18.1. | All                 |
| mlxlink           | Added support for all available PRBS patterns for each device like (Square wave patterns and PRBS13 patterns).                                                                                                                                      | All                 |
| mlxlink           | Added conguration for PRBS test mode per lane. For further information, see the "-lanes" ag in mlxlink Utility.                                                                                                                                     | All                 |
| resourceparse     | The resourceparse tool parses and prints data segments content. The parser's output is used by NVIDIA representatives for debugging and troubleshooting. For further information, see resourceparse Utility.                                        | Linux/ Windo ws     |

| Component/ Tool   | Description                                                                                                                                                                                                                                                                                                   | Operati ng System   |
|-------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
| Rev. 4.14.1       | Rev. 4.14.1                                                                                                                                                                                                                                                                                                   | Rev. 4.14.1         |
| Arm architecture  | [Beta] Added support for Arm64 architecture to ConnectX-4 Lx adapter cards.                                                                                                                                                                                                                                   | Windo ws            |
| Rev. 4.14.0-105   | Rev. 4.14.0-105                                                                                                                                                                                                                                                                                               | Rev. 4.14.0-105     |
| resourcedump      | Added support for "--virtual-hca-id" command. Now the tool can provide info on the virtual HCA (host channel adapter, NIC) ID. For further information see resourcedump Utility                                                                                                                               | Linux / Windo ws    |
| mlxlink           | HDR lane rate is now supported when in Pseudorandom Binary Sequence (PRBS) mode.                                                                                                                                                                                                                              | All                 |
| mlxreg            | Increased the registry keys the tool supports and now it exposes the full PRM. For additional information, refer to the PRM.                                                                                                                                                                                  | All                 |
| mlxcong           | BOOT_INTERRUPT_DIS parameter was added to mlxcong. When TRUE, legacy interrupts should not be used for receive/transmit indication. Polling should be used instead. Note: This is supported only if boot_legacy_interrupt_disable_supported is set to TRUE.                                                   | All                 |
| mlxlink           | mlxlink output can be printed now in JSON format by using the "--json" ag.                                                                                                                                                                                                                                    | All                 |
| int               | Enables the user to to insert information manually to the ash on components such as MFG/DEV GUID/MAC when no information exists after the burn process using the command "flint -d <device> sg <guid>" . If the information is not inserted manually, the existing GUID/MAC information will be used instead. | All                 |
| mlxlink           | Added supported for switching between NRZ/PAM4 speeds for new devices that support HDR/200G speeds (ConnectX-6, ConnectX-6 Dx, NVIDIA Quantum, NVIDIA Spectrum-2).                                                                                                                                            | All                 |
| Rev. 4.13.3       | Rev. 4.13.3                                                                                                                                                                                                                                                                                                   | Rev. 4.13.3         |

| Component/ Tool          | Description                                                                                                                                                                                                                                                                                                                   | Operati ng System   |
|--------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
| Binary Image Comparison  | Enables the user to verify a rmware image on a device which operates in livesh mode by comparing it with an existing binary rmware le. For further information see Comparing the Binary Image.                                                                                                                                | Linux/F reeBSD      |
| SDK                      | Added two new libraries to the WinMFT package for developing software that interacts with NVIDIA devices. The new SDK includes the mtcr and fastfwreset libs and headers.                                                                                                                                                     | Windo ws            |
| resourcedump             | Extracts and prints data segments generated by the rmware. It is supported in 5th generation NIC's devices. The dump output is used by NVIDIA for debug and troubleshooting. For further information see resourcedump Utility. Note: This utility is supported only on Python 3.0 and up.                                     | Linux Windo ws      |
| mlxreg                   | Added a new registry key: NCFG. This register is used to enable/disable device features and it is supported when ICMD_QUERY_CAPABILITY.ncfg_reg==1. For further information see mlxreg Utility                                                                                                                                | All                 |
| Rev. 4.13.0              | Rev. 4.13.0                                                                                                                                                                                                                                                                                                                   | Rev. 4.13.0         |
| Dynamic MSI-X Allocation | Dynamic MSI-X allocation capability allows users to control the number of MSI-X vectors allocated to a Virtual Function, thus, improve performance in guests systems. For further information of how to set this capability, see the "DYNAMIC_VF_MSIX_TABLE" parameter, in section MFT Supported Congurations and Parameters. | Windo ws            |
| Fast Firmware Reset      | Added support for a fast rmware reset (< 1 second) to ConnectX-5 adapter cards.                                                                                                                                                                                                                                               | Windo ws            |
| mlxfwreset               | [Beta] Added support for Socket Direct devices on Windows. Note: Please be aware, due to its quality level support, occasionally, bluescreens might occur.                                                                                                                                                                    | Windo ws            |

| Component/ Tool       | Description                                                                                                                                                                                                                                            | Operati ng System   |
|-----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
| mlxlink               | Added support for reading the "Link Downed Counter" and "Link Error Recovery Counter" in the mlxlink utility when using InniBand protocol only.                                                                                                        | All                 |
| mlxlink               | Added support for HDR PCIe grades in the EYE Opening Info in the mlxlink utility.                                                                                                                                                                      | All                 |
| mlxlink               | Added a new ag (show links) to dene the valid PCIe links. For further information, refer to mlxlink Utility examples.                                                                                                                                  | All                 |
| mlxcong               | Added the ATS_ENABLED TLV param. When set to TRUE, the device will support Address Translation Service (ATS).                                                                                                                                          | All                 |
| mlxfwreset            | Added save/restore ATS PCIE capability.                                                                                                                                                                                                                | All                 |
| mlxarchive            | Added support for MFA2 query using the mlxarchive tool. For further information refer to mlxarchive - Binary Files Compression Tool.                                                                                                                   | Linux FreeBS D      |
| mlxfwreset            | Added support for Live-Patch in ConnectX-5.                                                                                                                                                                                                            | All                 |
| Mitigation Techniques | Added HIGHENTROPYVA and LARGEADDRESSAWARE mitigation techniques. HIGHENTROPYVA - high-entropy 64-bit address space layout randomization (ASLR) LARGEADDRESSAWARE - indicates that the application can handle addresses larger than 2 gigabytes         | All                 |
| Preboot Boot Settings | Updated the LEGACY_BOOT_PROTOCOL settings, added an NVME option. For further information refer to MFT Supported Congurations and Parameters.                                                                                                           | All                 |
| mlxfwreset            | [Beta] Added a new reset option (reset-type) to the reset command of mlxfwreset. The user can see the supported reset-types by using the query command. For further information refer to mlxfwreset - Loading Firmware on 5th Generation Devices Tool. | All                 |
| mlxcong               | Added the VF_VPD_ENABLE parameter to mlxcong. When set, the VPD capability is exposed to Virtual Functions.                                                                                                                                            | All                 |

| Component/ Tool   | Description                                                                                                                                                                                                                                                                                                                                                                     | Operati ng System             |
|-------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------|
| OpenSSL           | Updated the OpenSSL to 1.0.2s.                                                                                                                                                                                                                                                                                                                                                  | All                           |
| mst Status        | Updated the way the GUID is displayed when running "mst status" on unmanaged switch systems. For example, Before the change: /dev/mst/SW_MT53000_7cfe900300c09830_li d-0x0036 /dev/ mst/SW_MT54000_98039b0300867b9a_lid- 0x0012 After the change: /dev/mst/SW_MT53000_SwitchIB_Mellanox_T echnologies_lid-0x0036 /de v/mst/SW_MT54000_Quantum_Mellanox_Technolo gies_lid-0x0012 | All                           |
| Rev. 4.12.0       | Rev. 4.12.0                                                                                                                                                                                                                                                                                                                                                                     | Rev. 4.12.0                   |
| .deb Package Name | Changed the name of *.deb les from 'mft- <version>.amd64.deb' to "mft_<version> _ amd64.deb' e.g., from mft-4.11.0-34.amd64.deb to mft_4.11.0- 34_amd64.deb                                                                                                                                                                                                                     | Linux                         |
| General           | Added support for Spectrum-2 based switch systems.                                                                                                                                                                                                                                                                                                                              | All                           |
| Cables            | Added support for HDR cables in mlxcables and mlxlink.                                                                                                                                                                                                                                                                                                                          | All                           |
| mlxfwmanager      | Enabled the option to query PLDM images in mlxfwmanager.                                                                                                                                                                                                                                                                                                                        | All                           |
| mlxlink           | mlxlink adjustment to enable an easier read of the access register MPEIN due to its structure change. MPEIN access register now works according to depth and pcie_index, node.                                                                                                                                                                                                  | All                           |
| fwtrace           | Added support for fwtrace in secure rmware without cs_token.                                                                                                                                                                                                                                                                                                                    | Linux (kernel 4.19 and above) |

| Component/ Tool   | Description                                                                                                                                                                                                           | Operati ng System   |
|-------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
| Switch Firmware   | Enabled the option to extract the rmware ISSU version from the switches' rmware image.                                                                                                                                | Linux/ MLNX- OS     |
| Zero Touch RoCE   | Added support for Zero Touch RoCE. It enables RoCE to operate on fabrics where no PFC nor ECN are congured. This makes RoCE conguration a breeze while still maintaining its superior high performance.               | All                 |
| int               | Enabled setting VSD when Memory Chip Controller (MCC) capability is enabled.                                                                                                                                          | All                 |
| int               | Added an option to reduce CPU utilization with "-- low_cpu" ag.                                                                                                                                                       | All                 |
| General           | Removed the COMFIG COMPACT denition.                                                                                                                                                                                  | Linux               |
| General           | Added support for libibmad 12.                                                                                                                                                                                        | Linux               |
| mlxcong           | Renamed the BOOT_RETRY_CNT1 parameter to BOOT_RETRY_CNT.                                                                                                                                                              | All                 |
| Bug Fixes         | See MFT Bug Fixes History                                                                                                                                                                                             | All                 |
| Rev. 4.11.0       | Rev. 4.11.0                                                                                                                                                                                                           | Rev. 4.11.0         |
| .deb Package Name | As of MFT v4.12.0, the name of *.deb les will be changed from 'mft- .amd64.deb' to 'mft_ _ amd64.deb' e.g., from mft-4.10.0-104.amd64.deb to mft_4.10.0- 104_amd64.deb                                                | All                 |
| Supported Devices | Added support for NVIDIA Quantum switch systems and ConnectX-6 Ready adapter cards. For further information on the ConnectX-6 adapter cards, please contact Support.                                                  | All                 |
| mlxarchive tool   | The mlxarchive tool allows the user to create a le with the mfa2 extension. The new le contains several binary les of a given rmware for dierent adapter cards. For further information, refer to section mlxarchive. | Linux FreeBS D      |
| mlxprivhost       | The ability to restrict the hosts from conguring the NIC. Meaning, only the Arm side will have the privilege to congure the NIC. Note: This utility is supported in BlueField devices only.                           | All                 |

| Component/ Tool        | Description                                                                                                                                                                                                               | Operati ng System   |
|------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
| mlxcong in BlueField   | Enables the user to manage (grant/restrict) mlxcong conguration privileges for BlueField Arm systems.                                                                                                                     | All                 |
| Bug Fixes              | See MFT Bug Fixes History                                                                                                                                                                                                 | All                 |
| Rev. 4.10.0            | Rev. 4.10.0                                                                                                                                                                                                               | Rev. 4.10.0         |
| ESXi                   | Added support for ESXi 6.7.                                                                                                                                                                                               | ESXi                |
| FreeBSD                | Added support for verbose output when running "mst status" in FreeBSD.                                                                                                                                                    | FreeBS D            |
| mlxfwreset             | Enabled mlxfwreset loading/unloading of the driver per a specic device in Linux OSes. Note: On Multi Host devices with rmware version lower than 1x.23.xxxx, the ag "--pci_link_downtime 2.5" must be added to mlxfwreset | Linux               |
| Secure Firmware        | int now handles all the burn parameters when MCC is enabled and displays the secure-FW CS tokens.                                                                                                                         | All                 |
| Supported Devices      | [Beta] Added support for BlueField SmartNIC.                                                                                                                                                                              | All                 |
| Mlxcong                | Added the option to query partial parameters                                                                                                                                                                              | All                 |
| Mlxcong                | Added the following new parameters: FLEX_PARSER_PROFILE_ENABLE ECPF_ESWITCH_MANAGER ECPF_PAGE_SUPPLIER SAFE_MODE_ENABLE SAFE_MODE_THERSHOLD BOOT_UNDI_NETWORK_WAIT                                                        | All                 |
| Bug Fixes              | See MFT Bug Fixes History                                                                                                                                                                                                 | Linux               |
| Rev. 4.9.1             | Rev. 4.9.1                                                                                                                                                                                                                | Rev. 4.9.1          |
| mlxfwreset             | Added support for mlxfwreset in Power9 platforms.                                                                                                                                                                         | Linux               |
| Rev. 4.9.0             | Rev. 4.9.0                                                                                                                                                                                                                | Rev. 4.9.0          |
| mlxfwreset             | Added support for a hot swap (or hot plug) of the PCIe slot.                                                                                                                                                              | Linux               |
| Secure Firmware Update | Added support for Secure Firmware Update to ConnectX-4 adapter cards.                                                                                                                                                     | All                 |

| Component/ Tool   | Description                                                                                                                                                                                                                                              | Operati ng System   |
|-------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
|                   | Enabled signing the package with an RSA 4096 bit keys.                                                                                                                                                                                                   | All                 |
|                   | Added support for setting the GUIDs when Secure Firmware Update is enabled.                                                                                                                                                                              | All                 |
| mlxcong           | Added the following mlxcong conguration parameters: AUTO_RELOAD DRIVER_SETTINGS EXP_ROM_PXE_ENABLE EXP_ROM_UEFI_ARM_ENABLE EXP_ROM_UEFI_X86_ENABLE INTERNAL_CPU_MODEL IPV4 IPV6 PCI_DATA_WR_ORDERING_MODE PXE_UNDI STATUS_UPDATE TCP TCPIP TRACER_ENABLE | All                 |
| mlxlink           | Added support for force speed conguration.                                                                                                                                                                                                               | All                 |
|                   | Added support for the PEPC (show_external_phy) register.                                                                                                                                                                                                 | All                 |
| mlxdump           | Added support for nvlog dump.                                                                                                                                                                                                                            | All                 |
| Rev. 4.8.0        | Rev. 4.8.0                                                                                                                                                                                                                                               | Rev. 4.8.0          |
| mlxcong           | Added support for hardware timestamp in ConnectX- 3/ConnectX- 3 Pro devices.                                                                                                                                                                             | All                 |
|                   | Added the following mlxcong conguration parameters: MULTI_PORT_VHCA_EN BOOT_LACP_DIS IP_OVER_VXLAN_PORT IP_OVER_VXLAN_EN UEFI_HII_EN IB_ROUTING_MODE_P1                                                                                                  | All                 |

| Component/ Tool                      | Description                                                                                                       | Operati ng System   |
|--------------------------------------|-------------------------------------------------------------------------------------------------------------------|---------------------|
|                                      | IB_ROUTING_MODE_P2 SRIOV_IB_ROUTING_MODE_P1 SRIOV_IB_ROUTING_MODE_P2                                              |                     |
| Secure Firmware Update               | Added support for Secure Firmware Update in ConnectX-5/ConnectX-5 Ex.                                             | All                 |
| Secure Firmware Update               | Added support for setting forbidden versions.                                                                     | All                 |
| FPGA management for JTAG Programming | Added the option to enable/disable FPGA management by the rmware for JTAG programming.                            | Linux               |
| Rev. 4.7.0                           |                                                                                                                   |                     |
| MST driver Microsoft certication     | MST driver Microsoft certication allows running tools in extended secure boot environment.                        | Windo ws            |
| Secure Firmware Update               | Added support for Secure Firmware Update in ConnectX-4 and ConnectX-4 Lx.                                         | Linux               |
| int                                  | Added sign command for secured images.                                                                            | Linux               |
| int                                  | Added a ag to enforce working in a non-secure mode, if available (according to security type).                    |                     |
| int                                  | Added expansion ROM CPU architecture to the int query when the expansion ROM is available.                        | All                 |
| mlxlink                              | Added a new tool that displays and congures port related data at the physical layer.                              | All                 |
| mlxcong                              | Added new mlxcong TLVs.                                                                                           | All                 |
| mlxcong                              | Added support for generating and applying TLV conguration les.                                                    | All                 |
| mlxdump                              | Added a new dump type 'fsdump' to support dumping ow steering tables.                                             | All                 |
| mst                                  | Added support for adding remote devices in mst remote when the target machine does not have an MST kernel loaded. | Linux               |
| mlxcables                            | Added the option to dump the data from all readable pages.                                                        | All                 |

| Component/ Tool   | Description                                                                                                                                      | Operati ng System             |
|-------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------|
|                   | Added support for burning cable rmware on In Service Firmware Update (ISFU) supporting cables.                                                   | All                           |
|                   | Added support to access the cable via the MTUSB, when the cable is connected to a compatible board.                                              | All                           |
| mlxfwreset        | Added support for MultiHost platforms.                                                                                                           | All                           |
| Rev. 4.6.0        | Rev. 4.6.0                                                                                                                                       | Rev. 4.6.0                    |
| Adapter Cards     | Added support for ConnectX-5/ConnectX-5 Ex adapter cards. Note: ConnectX-5/ConnectX-5 Ex adapter cards are currently at Beta level.              | All                           |
| mlxcong           | Added an option to query active (current) congurations in mlxcong.                                                                               | All                           |
|                   | Added new parameters in IB/ETH settings conguration: XFI_MODE, PHY_TYPE, FORCE_MODE                                                              | All                           |
|                   | Added a new parameter to the PCI conguration NON_PREFETCHABLE_PF_BAR                                                                             | All                           |
| mlxburn           | Added the ability to use mlxvpd to read the device VPD when using mlxburn.                                                                       | Linux, Windo ws, VMwar e ESXi |
| fwreset           | Added support for fwreset in PPC64 and PPC64LE platforms.                                                                                        | Linux                         |
| Rev. 4.5.0        | Rev. 4.5.0                                                                                                                                       | Rev. 4.5.0                    |
| General           | Added support for Innova IPsec 4 Lx EN /Innova Flex 4 Lx EN                                                                                      | Linux                         |
| General           | MFT package size has been reduced in Linux by separating the architecture specic RPMs, and in ESXi, by moving relevant tools to the OEM package. | Linux / ESXi                  |
| mlxcables         | Enhanced cable query capabilities. Added the additional registers below for debug purposes when running the query (-q) ag:                       | All                           |
|                   | device technology                                                                                                                                |                               |

| Component/ Tool   | Description                                                                                                                                                                                  | Operati ng System   |
|-------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
|                   | identier wavelength/attenuation speed/compliance                                                                                                                                             |                     |
|                   | Added a new query to read thresholds and monitor the cable's properties: Temperature Voltage RX/TX powers TX Bias                                                                            | All                 |
|                   | Added a new RAW format for printing the data of the cable's pages using the '--raw/--format raw' ags.                                                                                        | All                 |
| mlxcong           | Enabled mlxcong to work with a database that describes the meta data of the TLVs conguration of fth generation devices.                                                                      | All                 |
| mlxcong           | Added the following conguration TLVs to mlxcong: MPFS KEEP LINK UP SW OFFLOAD CONF                                                                                                           | All                 |
| mlxreg            | Added support for PPTT, PPRT and PPAOS access registers in switches.                                                                                                                         | All                 |
| int               | Added support for viewing and changing OEMs' device ash parameters using an IB device when using int.                                                                                        | All                 |
| Rev. 4.4.0        | Rev. 4.4.0                                                                                                                                                                                   | Rev. 4.4.0          |
| mlxfwreset        | Added support for mlxfwreset in PowerPC                                                                                                                                                      | Linux               |
| mlxcong           | Added the following new congurations: Number of TCs Number of VLs Enable DCBX in CEE mode Enable DCBX in IEEE mode Allow the NIC to accept DCBX conguration from the remote peer Enable DCBX | All                 |

| Component/ Tool   | Description                                                                                                                                                                                                                 | Operati ng System       |
|-------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------|
|                   | Enable the internal LLDP client Select which LLDP TLV will be generated by the NIC                                                                                                                                          |                         |
| General           | Added support for all tools to work when the MST driver is not installed                                                                                                                                                    | Linux                   |
| mlxcables         | Added support for dumping NVIDIA cables EEPROM by mstdump/mlxdump tools                                                                                                                                                     | Linux Windo ws FreeBS D |
| mlxcables         | Added a new tool (mlxcables) that reads/writes NVIDIA cable registers and queries the cables info                                                                                                                           | Linux Windo ws FreeBS D |
| Build             | Created one MFT package for all 64 bits FreeBSD OSs                                                                                                                                                                         | FreeBS D                |
| mlxfwmanager_pci  | Removed support for mlxfwmanager_pci tool (it is deprecated), since all the Linux tools can work without a kernel now. When required, use mlxfwmanager instead.                                                             | Linux                   |
| mcra              | Added support for clearing VSEC PCI semaphore by the mcra tool. The new capability can be used after killing a tool forcefully without clearing the semaphores. Supported devices: ConnectX-4, ConnectX-4 Lx and Connect-IB | All                     |
| mlxreg            | Added support for Switch-IB, Switch-IB 2 and Spectrum in the mlxreg tool                                                                                                                                                    | All                     |
| mlxcong           | Added the mlxcong tool to the MFT package for WinPE                                                                                                                                                                         | Windo ws                |
| mlxcong           | Added a backup command in mlxcong which allows user to save backup of the non-volatile congurations in a RAW le. This le can be set on the device by using the set_raw command                                              | All                     |
| Build             | Added support for running wrapped python tools (like fwtrace) in PPC64, PPC64LE and Arm platforms                                                                                                                           | Linux                   |

| Component/ Tool   | Description                                                                                                                                                         | Operati ng System   |
|-------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
| mlxreg            | Added support for PPRT and PPTT registers in ConnectX-4 and ConnectX-4 Lx                                                                                           | All                 |
| Rev. 4.3.0        | Rev. 4.3.0                                                                                                                                                          | Rev. 4.3.0          |
| General           | Added support for Spectrum device.                                                                                                                                  | All                 |
| General           | Added support for Switch-IB 2 device.                                                                                                                               | All                 |
| General           | Added support for ConnectX-4 and ConnectX-4 Lx in VMware Esxi.                                                                                                      | VMwar e ESXi        |
| General           | Added support for VMware ESXi 5.5 Native.                                                                                                                           | VMwar e ESXi        |
| General           | 4th generation and 5th generation IC devices are now also named Group I ICs and Group II ICs, respectively.                                                         | N/A                 |
| mlxcong           | Added support for setting some of the parameters in textual values in addition to numerical values.                                                                 | All                 |
| mlxcong           | Added new congurations: The PF log bar size The VF log bar size The number of PF MSIX The number of VF MSIX port owner Allow RD counters IP protocol used by exboot | All                 |
| mlxcong           | Added the option to display the conguration's default values.                                                                                                       | All                 |
| int               | Added support to calculate checksum on selected sections in the rmware image.                                                                                       | All                 |
| int               | Added the option to attach a timestamp to the rmware image.                                                                                                         | All                 |
| Burning Tools     | Improved rmware burn performance in livesh mode on 5th generation devices.                                                                                          | All                 |
| Burning Tools     | Added the ability to show the running rmware version in case it does not match with the burnt rmware                                                                | All                 |

| Component/ Tool   | Description                                                                                                                                                                                                   | Operati ng System         |
|-------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------|
|                   | version on the ash. This case generally occurs after rmware upgrade and before rmware reload.                                                                                                                 |                           |
| mlxreg            | Added support for mlxreg tool which can be used to modify access registers or to query them.                                                                                                                  | All                       |
| mst               | Created an mst device per physical function. It can be seen by running 'mst status -v'.                                                                                                                       | All                       |
| mlxfwmanager      | Added support to create self-extractors in VMware ESXi OSs.                                                                                                                                                   | VMwar e ESXi              |
| fwtrace           | Added support for the fwtrace tool in FreeBSD.                                                                                                                                                                | FreeBS D                  |
| mlxfwreset        | Added support for mlxfwreset in Windows and FreeBSD.                                                                                                                                                          | Windo ws FreeBS D         |
| Rev. 4.1.0        | Rev. 4.1.0                                                                                                                                                                                                    | Rev. 4.1.0                |
| General           | Added support for ConnectX-4 Lx                                                                                                                                                                               | Linux/ Windo ws/ FreeBS D |
| General           | Added support for ConnectX-4                                                                                                                                                                                  | FreeBS D                  |
| mlxcong           | Added support for the following congurations in ConnectX-4, ConnectX-4 Lx and Connect-IB: IB Dynamically Connect Internal Settings RoCE Congestion Control ECN RoCE Congestion Control Parameters Wake on LAN | Linux/ Windo ws/ FreeBS D |
| mlxcong           | Added support for the following congurations in ConnectX-3 and ConnectX-3 Pro: InniBand Boot Settings                                                                                                         | Linux/ Windo ws/ FreeBS D |

| Component/ Tool   | Description                                                                                                                                              | Operati ng System             |
|-------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------|
|                   | Preboot Boot Settings                                                                                                                                    |                               |
| mlxtrace          | Added support for MEM mode in ConnectX-4                                                                                                                 | Windo ws                      |
| cpld_update       | Added the cpld_update tool to the OEM package                                                                                                            | Linux                         |
| mlxfwreset        | Added support for resetting the rmware                                                                                                                   | Windo ws/ FreeBS D            |
| fwtrace           | Added support in FreeBSD                                                                                                                                 | FreeBS D                      |
| Burning Tools     | This version supports new ConnectX-4/Connect-IB rmware version format (MM.mm.ssss). It also enables upgrade of older rmware version format: MM.mmmm.ssss | All                           |
| Rev. 4.0.0        | Rev. 4.0.0                                                                                                                                               | Rev. 4.0.0                    |
| General           | Added support for ConnectX-4 device                                                                                                                      | Linux/ Windo ws               |
|                   | Removed support for ConnectX and ConnectX-2                                                                                                              | All                           |
| mlx_fpga          | Added a new tool that dumps registers and burns hardware for FPGA                                                                                        | Linux                         |
| mlxcong           | Added support for ConnectX-4 and Connect-IB (Beta level)                                                                                                 | Linux/ Windo ws/ VMwar e ESXi |
| mlxfwmanager      | Added support for FreeBSD and VMware ESXi                                                                                                                | FreeBS D/ VMwar e ESXi        |
| mlxburn           | Added support for VMware ESXi                                                                                                                            | VMwar e ESXi                  |
| Rev. 3.8.0        | Rev. 3.8.0                                                                                                                                               | Rev. 3.8.0                    |

| Component/ Tool   | Description                                        | Operati ng System                       |
|-------------------|----------------------------------------------------|-----------------------------------------|
| General           | Added support for Switch-IB device (at beta level) | Linux/ Windo ws                         |
|                   | Added support for Debian/Ubuntu in PPC64 platform  | Linux                                   |
|                   | Added support for ESXi 2015 OS (Native)            | VMwar e ESXi                            |
| mlxphyburn        | Added support for burning Aquantia external PHY    | Linux                                   |
| mlxcong           | Added support for changing BAR size parameter      | Linux/ Windo ws/ VMwar e ESXi           |
| Rev. 3.7.1        | Rev. 3.7.1                                         | Rev. 3.7.1                              |
| Bug Fixes         | See MFT Bug Fixes History                          | Linux/ Windo ws/ VMwar e ESXi/ FreeBS D |
| Rev. 3.7.0        | Rev. 3.7.0                                         | Rev. 3.7.0                              |
| mlxfwmanager      | Added online rmware update                         | Linux/ Windo ws/ VMwar e ESXi           |
| mlxburn           | Added concurrency support to VPD read              | Linux/ Windo ws                         |
|                   | Added mlxburn to MFT                               | FreeBS D                                |
| int               | Added concurrency support to query rmware          | Linux/ Windo ws/ VMwar                  |

| Component/ Tool   | Description                                                                                                                                | Operati ng System   |
|-------------------|--------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
|                   |                                                                                                                                            | e ESXi/ FreeBS D    |
| General           | Added support for Arm platform and Power8                                                                                                  | Linux               |
|                   | Removed support for x86                                                                                                                    | Windo ws            |
| mlxfwreset        | Firmware reset for Connect-IB                                                                                                              | Linux               |
| fwtrace           | Added fwtrace tool                                                                                                                         | Windo ws            |
| Rev. 3.6.1        |                                                                                                                                            |                     |
| mlxcong           | Added mlxcong tool for changing non volatile conguration on device                                                                         | Windo ws            |
| Burning Tools     | Added support for micron ash in int and updated production burn ow on Connect-IB                                                           | Windo ws            |
| Rev. 3.6.0        |                                                                                                                                            |                     |
| mlxcong           | Added mlxcong tool for changing non volatile conguration on device                                                                         | Linux/V Mware ESXi  |
| Burning Tools     | Added support for micron ash in int and updated production burn ow on Connect-IB                                                           | Linux/V Mware ESXi  |
| mtserver          | Added support for mstserver                                                                                                                | FreeBS D            |
| Rev. 3.5.1        |                                                                                                                                            |                     |
| package content   | Added support for the following tools: mst, mlxfwmanager, itrace, mlxtrace, mlxdump, mlxmcg, wqdump, mcra, mget_temp, pckt_drop, mlxuptime | VMwar e ESXi        |
| int mstdump       | Added support for ConnectX-3 Pro                                                                                                           | VMwar e ESXi        |
|                   | Redesigned the utility to make its look and feel more user friendly                                                                        | VMwar e ESXi        |

| Component/ Tool   | Description                                                                                                                                                                                                                                          | Operati ng System   |
|-------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
|                   | Added support for ConnectX-3 Pro                                                                                                                                                                                                                     | VMwar e ESXi        |
| Rev. 3.5.0        | Rev. 3.5.0                                                                                                                                                                                                                                           | Rev. 3.5.0          |
| int/wqdump        | Redesigned the int and wqdump utility to make their look and feel more user friendly                                                                                                                                                                 | Linux/ Windo ws     |
| int               | Added support for brom in Connect-IB                                                                                                                                                                                                                 | Linux/ Windo ws     |
| mlxmdio           | Added support for the mlxmdio utility                                                                                                                                                                                                                | Linux               |
| mlxfwmanager      | Added support for Connect-IB                                                                                                                                                                                                                         | Linux/ Windo ws     |
| FreeBSD           | Added support for FreeBSD operating system (at beta level)                                                                                                                                                                                           | FreeBS D            |
| Rev. 3.1.0        | Rev. 3.1.0                                                                                                                                                                                                                                           | Rev. 3.1.0          |
| General           | The MFT package now has 2 installation avours - standard (default mode) and 'OEM'. The OEM mode provides the following extra functionality: Tools for creating mlxfwmanager package Several features for int that are used in Connect- IB production | Linux               |
| Flint             | Added support for burning Connect-IB via rmware interface. The '-override_cache_replacement' ag is not needed. This provides a 'safe' rmware update ow, without the risk of rmware or driver hanging                                                 | Linux               |
| mlxfwmanager      | Added support for the mlxfwmanager utility (at Beta level)                                                                                                                                                                                           | Linux               |
| mlxuptime         | Added support for the mlxuptime utility (at Beta level)                                                                                                                                                                                              | Linux               |
| Rev. 3.0.0        | Rev. 3.0.0                                                                                                                                                                                                                                           | Rev. 3.0.0          |
| General           | Added support for Connect-IB device (at beta level)                                                                                                                                                                                                  | Linux/ Windo        |

| Component/ Tool   | Description                                                                                                                                                         | Operati ng System   |
|-------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
|                   |                                                                                                                                                                     | ws                  |
|                   | Added support for ConnectX-3 Pro device (at beta level)                                                                                                             | Linux/ Windo ws     |
|                   | Added support for Ubuntu operating system                                                                                                                           | Linux               |
|                   | Added support for running tools against PCI device [domain]:bus:dev.fn like: 0000:1a:00.0 or 1a:00.0 and devices used by OFED driver like: mlx4_0                   | Linux               |
|                   | The package contains only the int rmware update tool. Other debug tools were removed                                                                                | Windo ws            |
| int               | Added support for new ash types: N25Q0XX (Micron) and W25Xxx (Winbond)                                                                                              | Linux/ Windo ws     |
| mlxdump           | Added support for the mlxdump utility (at beta level)                                                                                                               | Linux/ Windo ws     |
| mlxmcg            | Renamed mcg to mlxmcg                                                                                                                                               | Linux/ Windo ws     |
| spark             | spark was removed from MFT version 3.0.0                                                                                                                            | Linux/ Windo ws     |
| Supported Devices | The following adapter cards and switch systems are no longer supported in MFT version 3.0.0: InniHost 4X InniHost III Ex InniHost III Lx 4X InniScale InniScale III | Linux/ Windo ws     |
| Rev. 2.7.2b       | Rev. 2.7.2b                                                                                                                                                         | Rev. 2.7.2b         |
| All               | Added support for WinPE 4.0 OS                                                                                                                                      | Windo ws            |
| Rev. 2.7.2        | Rev. 2.7.2                                                                                                                                                          | Rev. 2.7.2          |

| Component/ Tool                                                | Description                                                                                                                                                                                                                                                                                                                                                                                                                                                                | Operati ng System   |
|----------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
| General                                                        | It is no longer required to run mst start/stop when using WinMFT tools. The service is automatically loaded/unloaded when an MFT tool is running. The mst service installation was removed from the setup                                                                                                                                                                                                                                                                  | Windo ws            |
|                                                                | Added support for SwitchX silicon devices                                                                                                                                                                                                                                                                                                                                                                                                                                  | Windo ws            |
| int                                                            | Added support for Atmel AT25DFxx ash family                                                                                                                                                                                                                                                                                                                                                                                                                                | Windo ws            |
|                                                                | Added support for burning rmware via Command Line Interface (CLI) on SwitchX devices                                                                                                                                                                                                                                                                                                                                                                                       | Windo ws            |
| mget_temp                                                      | mget_temp displays a more accurate temperature reading for ConnectX-2 and ConnectX-3 devices by using the adapter's specic thermal calibration data                                                                                                                                                                                                                                                                                                                        | Windo ws            |
| Rev. 2.7.1a                                                    | Rev. 2.7.1a                                                                                                                                                                                                                                                                                                                                                                                                                                                                | Rev. 2.7.1a         |
| Added the mcg tool (Beta level)                                | The mcg tool displays the current multicast groups and ow steering rules congured in the device. Target users: Developers of Flow Steering aware applications. This tool dumps the internal steering table which is used by the device to steer Ethernet packets and Multicast IB packets to the correct destination QPs. Each line in the table shows a single lter and a list of destination QPs. Packets that match the lter are steered to the list of destination QPs | Linux               |
| Removed support for In-band access on OFED 1.4 InniBand driver | In-band access is supported using OFED 1.5.X and higher                                                                                                                                                                                                                                                                                                                                                                                                                    | Linux               |
| Rev. 2.7.1                                                     | Rev. 2.7.1                                                                                                                                                                                                                                                                                                                                                                                                                                                                 | Rev. 2.7.1          |
| General                                                        | Added mlxcong tool. This tool sets rmware congurations for NVIDIA adapters. These congurations are nonvolatile they apply over device reboots. For further details, please run 'mlxcong -h'. The tool is at beta level                                                                                                                                                                                                                                                     | Linux               |
|                                                                | Added support for NVIDIA ConnectX-3 silicon device                                                                                                                                                                                                                                                                                                                                                                                                                         | Windo ws            |

| Component/ Tool         | Description                                                                                                                                                                                                                                                                        | Operati ng System   |
|-------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
|                         | Added the I2CBridge (Dimax's Driver for USB to I2C Adapter) as part of the WinMFT installation package. However, the I2CBridge is not installed by default                                                                                                                         | Windo ws            |
| MFT installation change | Removed the isw tool. The isw tool functionality was replaced by the "mlxi2c" tool. For example, to scan the devices on the i2c bus, run: > mlxi2c -d <dev> scan instead of > isw -d <dev>                                                                                         | Windo ws            |
| mget_temp               | mget_temp displays a more accurate temperature for ConnectX-2 devices by using chip specic thermal calibration data                                                                                                                                                                | Linux               |
| int                     | Added support for Atmel AT25DFxx ash family                                                                                                                                                                                                                                        | Linux               |
| int                     | Cleared error messages displayed when trying to burn rmware image of a dierent device. For example when burning ConnectX-2 rmware image on ConnectX-3 device                                                                                                                       | Linux               |
| int                     | Added support for ash type SST25VF016B                                                                                                                                                                                                                                             | Windo ws            |
| int                     | Added support for ash type M25PX16                                                                                                                                                                                                                                                 | Windo ws            |
| int                     | The ROM section in the image now contains multiple boot images. Therefore int was modied to display information for all of the images in the ROM section. Added support to display/burn UEFI ROM/                                                                                  | Windo ws            |
| int                     | Added an option to set the VSD and GUIDs in a binary image le. This is useful for production to prepare images for pre-assembly ash burning. These new commands are supported by NVIDIA 4th generation devices                                                                     | Windo ws            |
| int                     | Added an option to set the VSD and GUIDs on an already burnt device. These commands ('sg' and 'sv') re-burn the existing image with the given GUIDs or VSD. When the 'sg' command is applied on a device with blank (0x) GUIDs, it updates the GUIDs without re- burning the image | Windo ws            |

| Component/ Tool   | Description                                                                                                                                                                                                                                                                                                                                      | Operati ng System   |
|-------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
| mst               | Added support for using ibnetdiscover in the 'mst ib add' command                                                                                                                                                                                                                                                                                | Windo ws            |
| mlxburn           | Added support for VPD read/write                                                                                                                                                                                                                                                                                                                 | Windo ws            |
| Rev. 2.7.0a       | Rev. 2.7.0a                                                                                                                                                                                                                                                                                                                                      | Rev. 2.7.0a         |
| Bug Fixes         | See .MFT Bug Fixes History v4.18.1                                                                                                                                                                                                                                                                                                               | Linux               |
| Rev. 2.7.0        | Rev. 2.7.0                                                                                                                                                                                                                                                                                                                                       | Rev. 2.7.0          |
| General           | Added support for NVIDIA ConnectX-3 and SwitchX silicon devices                                                                                                                                                                                                                                                                                  | Linux               |
| General           | Added Secure host feature which enables ConnectX family devices to block access to its internal hardware registers. The hardware access in this mode is allowed only if a correct 64 bits key is provided (see int changes). MFT tools cannot run on a device with hardware access disabled. This feature is enabled only with supporting rmware | Linux               |
| General           | Removed support for Itanium (ia64)                                                                                                                                                                                                                                                                                                               | Linux               |
| int               | Added the following commands: enable/disable access to the hardware set/change the key used to enable access to the hardware                                                                                                                                                                                                                     | Linux               |
| int               | The ROM section in the image now contains multiple boot images. Therefore the int was modied to display information for all of the images in the ROM section                                                                                                                                                                                     | Linux               |
| int               | Added support to display/burn UEFI ROM                                                                                                                                                                                                                                                                                                           | Linux               |
| int               | Added support for burning rmware via Command Line interface on SwitchX devices                                                                                                                                                                                                                                                                   | Linux               |
| Mlxburn           | Added option to add or replace a single keyword in the VPD writable section (-vpd_set_keyword ag)                                                                                                                                                                                                                                                | Linux               |
| Mlxburn           | Added the option to set a binary VPD eld data                                                                                                                                                                                                                                                                                                    | Linux               |

| Component/ Tool         | Description                                                                                                                                                                                                                                                                                                     | Operati ng System   |
|-------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
| MFT installation        | Added the option --without-kernel which allows user to install MFT without the mst kernel                                                                                                                                                                                                                       | Linux               |
| Rev. 2.6.2              |                                                                                                                                                                                                                                                                                                                 |                     |
| MFT installation change | RPM based installation: Applications are installed using a pre-compiled binary RPM Kernel modules are distributed as a source RPM and compiled by the installation script Fast installation process                                                                                                             | Linux               |
| MFT installation change | Removed prerequisite libraries: expat and zlib-devel                                                                                                                                                                                                                                                            | Linux               |
|                         | The package tools, libraries and headers are now installed under:{ prex }/bin or { prex }/lib and { prex }/include dirs. Directory / usr/mst is not created. For example, the 'mread', 'mwrite' and 'mcra' tools that were previously installed by default under /usr/mst/bin, now are installed under /usr/bin | Linux               |
|                         |                                                                                                                                                                                                                                                                                                                 | Linux               |
|                         | Removed the InniScale and InniBridge tools                                                                                                                                                                                                                                                                      | Linux               |
|                         | Removed the Innivision tool set                                                                                                                                                                                                                                                                                 | Linux               |
|                         | Removed the isw tool. The isw tool functionality was replaced by the "mlxi2c" tool. For example, to scan the devices on the i2c bus, run: > mlxi2c -d <dev> scan instead of > isw -d <dev>                                                                                                                      | Linux               |
| int                     | Added support for ash type SST25VF016B                                                                                                                                                                                                                                                                          | Linux               |
| int                     | Added support for ash type M25PX16                                                                                                                                                                                                                                                                              | Linux               |
| int                     | Added an option to set the VSD and GUIDs in a binary image le. This is useful for production to prepare images for pre-assembly ash burning. These new commands are supported by NVIDIA 4th generation devices                                                                                                  | Linux               |
| int                     | Added an option to set the VSD and GUIDs on an already burnt device. These commands ('sg' and 'sv') re-burn the existing image with the given GUIDs or VSD.                                                                                                                                                     | Linux               |

| Component/ Tool         | Description                                                                                                                                                                                                                                                                                                                                       | Operati ng System   |
|-------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------|
|                         | When the 'sg' command is applied on a device with blank (0x) GUIDs, it updates the GUIDs without re- burning the image                                                                                                                                                                                                                            |                     |
| mst                     | Added support for using ibutils2/ibdiagnet and ibnetdiscover in the 'mst ib add' command                                                                                                                                                                                                                                                          | Linux               |
| mst                     | Removed the _uar, _msix and _ddr devices from the mst device list                                                                                                                                                                                                                                                                                 | Linux               |
| Debug tools             | Added support for routing I2C bus to the IS4 device on IS50XX systems                                                                                                                                                                                                                                                                             | Linux               |
| Rev. 2.6.1              |                                                                                                                                                                                                                                                                                                                                                   |                     |
| Bug Fixes               | See .MFT Bug Fixes History v4.18.1                                                                                                                                                                                                                                                                                                                | Linux               |
| Rev. 2.6.0              |                                                                                                                                                                                                                                                                                                                                                   |                     |
| MFT installation change | Added the options: --without-image-generation, -- disable-dc, and --without-kernel which allow for a partial installation in order to avoid problems with SW dependencies                                                                                                                                                                         | Linux               |
| MFT installation change | Now allows a non-root user to prepare MFT RPMs                                                                                                                                                                                                                                                                                                    | Linux               |
| All                     | Added ConnectX-2 and BridgeX support                                                                                                                                                                                                                                                                                                              | Linux/ Windo ws     |
| int                     | Added a CRC check for the full image                                                                                                                                                                                                                                                                                                              | Linux               |
|                         | Support for query/burn of clp-gpxe ROM                                                                                                                                                                                                                                                                                                            | Linux               |
|                         | Prevents burning a ConnectX-2 image onto a ConnectX device and vice versa                                                                                                                                                                                                                                                                         | Linux               |
|                         | Added a logging option to int                                                                                                                                                                                                                                                                                                                     | Linux               |
|                         | For the ConnectX device family only: Added commands for an independent burn/read/remove of an Expansion ROM image. For rmware versions earlier than 2.7.000 : It is possible to read the ROM image, or to replace an already existing ROM image (by the burn command). However, burning a new ROM image in case a previous image did not exist is | Linux               |

| Component/ Tool   | Description                                                                                                           | Operati ng System   |
|-------------------|-----------------------------------------------------------------------------------------------------------------------|---------------------|
|                   | not possible, nor is it possible to remove an existing ROM image                                                      |                     |
| mlxburn           | Added the -fw_dir option which looks for a suitable rmware le in the given directory                                  | Linux               |
| mlxburn           | Support for generating a non-fail-safe image for ConnectX/ConnectX-2, InniScale IV, and BridgeX devices               | Linux               |
| Debug tools       | Updated the mlxi2c utility                                                                                            | Linux               |
| Debug tools       | Added the mget_temp utility which reads the temperature of the ConnectX/ConnectX-2, InniScale IV, and BridgeX devices | Linux               |

## MFT Bug Fixes History

The table below lists the history of bugs xed. For a list of old Bug Fixes, please see MFT Archived Bug Fixes le.

|   Internal Ref. No. | Issue                                                                                                           |
|---------------------|-----------------------------------------------------------------------------------------------------------------|
|             3832522 | Description: Created VMware domain security policy according to the needs of MFT plugins.                       |
|             3832522 | Keywords: VMware                                                                                                |
|             3832522 | Discovered in Version: 4.26.1.102                                                                               |
|             3832522 | Fixed in Release: 4.29.0                                                                                        |
|             3993256 | Description: Corrected the order of reading data via I2C from big endian to little endian                       |
|             3993256 | Keywords: I2C                                                                                                   |
|             3993256 | Discovered in Version: 4.28.0                                                                                   |
|             3993256 | Fixed in Release: 4.29.0                                                                                        |
|             3880918 | Description: Added a validation that states that the provided path is a le and provided a better error message. |
|             3880918 | Keywords: Validation, path                                                                                      |

|   Internal Ref. No. | Issue                                                                                                                                                                                               |
|---------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|                     | Discovered in Version: 4.28.0                                                                                                                                                                       |
|                     | Fixed in Release: 4.29.0                                                                                                                                                                            |
|             3953339 | Description: Added a warning message before deprecating the support for OpenSSL engine in the next release.                                                                                         |
|             3953339 | Keywords: OpenSSL                                                                                                                                                                                   |
|             3953339 | Discovered in Version: 4.28.0                                                                                                                                                                       |
|             3953339 | Fixed in Release: 4.29.0                                                                                                                                                                            |
|             3886315 | Description: To reset or shut down the BlueField Arm, it is mandatory to specify the --sync 0 argument with reset level 1 and reset type 3 or 4. For example: 'mlxfwreset -d -l 1 -t 4 --sync 0 r'. |
|             3886315 | Keywords: BlueField Arm, shutdown                                                                                                                                                                   |
|             3886315 | Discovered in Version: 4.28.0                                                                                                                                                                       |
|             3886315 | Fixed in Release: 4.29.0                                                                                                                                                                            |
|             3819004 | Description: int's CMIS burn ow for cables ignores signals (e.g. CTRL+C) during the burn.                                                                                                           |
|             3819004 | Keywords: CMIS, burn                                                                                                                                                                                |
|             3819004 | Discovered in Version: 4.28.0                                                                                                                                                                       |
|             3819004 | Fixed in Release: 4.29.0                                                                                                                                                                            |
|             3645548 | Description: Fixed an issue that led to wrong M1-M4 measurements calculation when using ConnecX-7.                                                                                                  |
|             3645548 | Keywords: M1-M4 measurements, ConnecX-7                                                                                                                                                             |
|             3645548 | Discovered in Version: 4.26.0                                                                                                                                                                       |
|             3645548 | Fixed in Release: 4.26.1                                                                                                                                                                            |
|             3632765 | Description: Fixed an issue that occurred when attempting to unzip the mlxfwmanager self-extractor.                                                                                                 |
|             3632765 | Keywords: mlxfwmanager, unzipping                                                                                                                                                                   |
|             3632765 | Discovered in Version: 4.25.0                                                                                                                                                                       |
|             3632765 | Fixed in Release: 4.26.0                                                                                                                                                                            |
|             3582574 | Description: Fixed an issue that prevented ConnectX-5 EX reset using the fastfwreset tool.                                                                                                          |

|   Internal Ref. No. | Issue                                                                                                                                                                                                                                          |
|---------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|                     | Keywords: fastfwreset                                                                                                                                                                                                                          |
|                     | Discovered in Version: 4.25.0                                                                                                                                                                                                                  |
|                     | Fixed in Release: 4.26.0                                                                                                                                                                                                                       |
|                     | Description: Fixed an issue that caused incorrect enumeration in NVIDIA devices.                                                                                                                                                               |
|             3582575 | Keywords: incorrect enumeration                                                                                                                                                                                                                |
|                     | Discovered in Version: 4.25.0                                                                                                                                                                                                                  |
|                     | Fixed in Release: 4.26.0                                                                                                                                                                                                                       |
|                     | Description: Fixed an issue where mlxdump did not work with Quantum-2 switches due to the absence of the Quantum2.csv le from the C:\Program Files\Mellanox\WinMFT\mstdump_dbs\ folder.                                                        |
|             3613010 | Keywords: mlxdump, Quantum-2                                                                                                                                                                                                                   |
|                     | Discovered in Version: 4.25.0                                                                                                                                                                                                                  |
|                     | Fixed in Release: 4.26.0                                                                                                                                                                                                                       |
|                     | Description: Fixed an issue that occurred when two MFT tools were running simultaneously, and while one of them loaded the driver, the second tool, which was not supposed to reload it in this case, failed to discover the Mellanox devices. |
|             3474570 | Keywords: Driver reload                                                                                                                                                                                                                        |
|                     | Discovered in Version: 4.24.0                                                                                                                                                                                                                  |
|                     | Fixed in Release: 4.25.0                                                                                                                                                                                                                       |
|             3471307 | Keywords: Eye information, ConnectX-7                                                                                                                                                                                                          |
|                     | Discovered in Version: 4.23.0                                                                                                                                                                                                                  |
|                     | Fixed in Release: 4.25.0                                                                                                                                                                                                                       |
|             3321384 | Description: Fixed an issue with Zlib data compression library by updating Zlib to Version 1.2.13.                                                                                                                                             |
|                     | Keywords: Zlib, software library                                                                                                                                                                                                               |
|                     | Fixed in Release: 4.23.0                                                                                                                                                                                                                       |

|   Internal Ref. No. | Issue                                                                                                                                                                                    |
|---------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|             3272703 | Description: Fixed an issue that prevented the RM loopback for ConnectX6/Dx from being applicable over 50G\lane link speeds.                                                             |
|                     | Keywords: mlxlink                                                                                                                                                                        |
|                     | Discovered in Version: 4.20.0                                                                                                                                                            |
|                     | Fixed in Release: 4.23.0                                                                                                                                                                 |
|                     | Description: Fixed an issue that caused multiple InniBand devices to be accessed in the same run.                                                                                        |
|             3255683 | Keywords: IB devices                                                                                                                                                                     |
|                     | Discovered in Version: 4.21.0                                                                                                                                                            |
|                     | Fixed in Release: 4.23.0                                                                                                                                                                 |
|                     | Description: Fixed an issue that prevented the "mlxlink_ext" tool from properly running when an ADB le had Windows-style line endings.                                                   |
|             3236623 | Keywords: mlxlink                                                                                                                                                                        |
|                     | Discovered in Version: 4.16.3                                                                                                                                                            |
|                     | Fixed in Release: 4.23.0                                                                                                                                                                 |
|             3178976 | Description: Fixed an issue where MST returned an invalid order of PCI BDFs assigned to ConnectX cards. Keywords: MST, ConnectX cards                                                    |
|                     | 4.22.0                                                                                                                                                                                   |
|                     | Discovered in Version:                                                                                                                                                                   |
|                     | Fixed in Release: 4.23.0                                                                                                                                                                 |
|             2940025 | Description: Fixed an issue that caused MFT tools long execution time (i.e blackout) by changing the device discovery ow.                                                                |
|                     | Keywords: Device discovery ow                                                                                                                                                            |
|                     | Discovered in Version: 4.23.0                                                                                                                                                            |
|             3171708 | Description: Fixed an issue that resulted in the tool not discovering the NIC when it was sitting behind CPU Socket 1 (dierent Rootport), thus preventing the rmware from being updated. |
|                     | Keywords: CPU, Socket 1/0, rmware update                                                                                                                                                 |
|                     | Discovered in Version: 4.21.0                                                                                                                                                            |

<!-- image -->

|   Internal Ref. No. | Issue                                                                                                                                                                                                 |
|---------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|                     | Fixed in Release: 4.22.1                                                                                                                                                                              |
|             3179769 | Description: Removed dl_down counter information from the PCIe show_counter command.                                                                                                                  |
|             3179769 | Keywords: mlxlink, PCIe                                                                                                                                                                               |
|             3179769 | Discovered in Version: 4.21.0                                                                                                                                                                         |
|             3179769 | CFixed in Release: 4.22.0                                                                                                                                                                             |
|             1923665 | Description: mlxburn is not signed for Windows operating systems.                                                                                                                                     |
|             1923665 | Keywords: mlxburn, Windows, operating system, signature                                                                                                                                               |
|             1923665 | Discovered in Version: 4.13.0                                                                                                                                                                         |
|             1923665 | Fixed in Release: 4.21.0                                                                                                                                                                              |
|             2921910 | Description: Added support for large access registers such as IMPORT_KEK_HANDLE.                                                                                                                      |
|             2921910 | Keywords: mlxreg                                                                                                                                                                                      |
|             2921910 | Discovered in Version: 4.18.0                                                                                                                                                                         |
|             2921910 | Fixed in Release: 4.20.0                                                                                                                                                                              |
|             2855158 | Description: Fixed and issue that prevented fastfwreset from enabling the device. To avoid such situation, a new parameter was added '-p' to disable the functionality of disable hot plug interrupt. |
|             2855158 | Keywords: fastfwreset                                                                                                                                                                                 |
|             2855158 | Discovered in Version: 4.18.0                                                                                                                                                                         |
|             2855158 | Fixed in Release: 4.20.0                                                                                                                                                                              |
|             2834389 | Description: Limited the SET operations on IB devices to registers of up to 240 bytes.                                                                                                                |
|             2834389 | Keywords: mlxreg                                                                                                                                                                                      |
|             2834389 | Discovered in Version: 4.18.0                                                                                                                                                                         |
|             2834389 | Fixed in Release: 4.20.0                                                                                                                                                                              |
|             2274123 | Description: mlxfwreset is supported on SmartNic devices on Windows OS only if the device's name format is "mt*_pciconf*" and not "**:**.*".                                                          |
|             2274123 | Keywords: mlxfwreset                                                                                                                                                                                  |

|   Internal Ref. No. | Issue                                                                                                                                       |
|---------------------|---------------------------------------------------------------------------------------------------------------------------------------------|
|                     | Discovered in Version: 4.16.0                                                                                                               |
|                     | Fixed in Release: 4.20.0                                                                                                                    |
|             2871042 | Description: mlxfwmanager default query on switches will take pci_cr0 instead of pciconf0, which is expected to fail in secure-fw switches. |
|             2871042 | Keywords: mlxfwmanager, pci_cr0, pciconf                                                                                                    |
|             2871042 | Discovered in Version: 4.18.0                                                                                                               |
|             2871042 | Fixed in Release: 4.20.0                                                                                                                    |
|             2580945 | Description: Host reboot may reboot the Arm side as well if the device's conguration is done via mlxcong.                                   |
|             2580945 | Keywords: Non-Volatile conguration, Arm, reboot                                                                                             |
|             2580945 | Discovered in Version: 4.16.3                                                                                                               |
|             2580945 | Fixed in Release: 4.18.1                                                                                                                    |
|             2850979 | Description: Fixed mlxlink PCIe link validation ow on NVIDIA BlueField controller mode.                                                     |
|             2850979 | Keywords: mlxlink, PCIe, NVIDIA BlueField                                                                                                   |
|             2850979 | Discovered in Version: 4.17.0                                                                                                               |
|             2850979 | Fixed in Release: 4.18.0                                                                                                                    |
|             2578359 | Description: Using Phyless reset with level 4 (warm reboot with NIC phyless reset) may result in hardware errors and link dropping.         |
|             2578359 | Keywords: Phyless reset                                                                                                                     |
|             2578359 | Discovered in Version: 4.17.0                                                                                                               |
|             2578359 | Fixed in Release: 4.18.0                                                                                                                    |
|             2665520 | Description: Issuing mlxfwreset -l 4 in a multihost system or within a DPU device will lead to the host reboot without aecting the device.  |
|             2665520 | Keywords: Multihost; host reboot                                                                                                            |
|             2665520 | Discovered in Version: 4.17.0                                                                                                               |
|             2665520 | Fixed in Release: 4.18.0                                                                                                                    |
|             2578580 | Description: Fixed an issue that resulted in getting MVPD read errors from the mlxfwmanager during fast reboot.                             |

|   Internal Ref. No. | Issue                                                                                                                                                                                                                                                                   |
|---------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|                     | Keywords: mlxfwmanager, MVPD_READ4 failed, fast reboot                                                                                                                                                                                                                  |
|                     | Discovered in Version: 4.16.0                                                                                                                                                                                                                                           |
|                     | Fixed in Release: 4.17.0                                                                                                                                                                                                                                                |
|             2628490 | Keywords: int                                                                                                                                                                                                                                                           |
|                     | Discovered in Version: 4.16.0                                                                                                                                                                                                                                           |
|                     | Fixed in Release: 4.17.0                                                                                                                                                                                                                                                |
|             2395589 | Description: Changed the int "--activate" ag behavior to include a minimal delay of 1 second to avoid disconnections if the connected port is being activated. To use the "legacy" activation ow, use the "--activate_delay_sec 0" command.                             |
|                     | Keywords: "--activate" ag, int                                                                                                                                                                                                                                          |
|                     | Discovered in Version: 4.16.0                                                                                                                                                                                                                                           |
|                     | Fixed in Release: 4.17.0                                                                                                                                                                                                                                                |
|             2494596 | Description: Flint now supports the "--activate_delay_sec" ag which performs the activation on the newly burned rmware after the specied delay. Note: The burn ow will be locked after this command has been sent for a couple of minutes, until activation ow is done. |
|                     | Keywords: "--activate_delay_sec" ag, int                                                                                                                                                                                                                                |
|                     | Discovered in Version: 4.16.0                                                                                                                                                                                                                                           |
|                     | Fixed in Release: 4.17.0                                                                                                                                                                                                                                                |
|             2443427 | Description: Fixed an issue that resulted in "--json" ag not working with features that require a user conrmation. Note: Despite the x, it is recommended to use the "--json" ag with the force ag set to yes.                                                          |
|             2443427 | Keywords: mlxlink                                                                                                                                                                                                                                                       |
|             2443427 | Discovered in Version: 4.16.0                                                                                                                                                                                                                                           |
|             2443427 | Fixed in Release: 4.17.0                                                                                                                                                                                                                                                |

|   Internal Ref. No. | Issue                                                                                                                                                      |
|---------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------|
|             2071210 | Description: mlxcong query for the BOOT_INTERRUPT_DIS TLV shows a wrong value in the "current value" eld.                                                  |
|             2071210 | Keywords: mlxcong                                                                                                                                          |
|             2071210 | Discovered in Version: 4.14.0-105                                                                                                                          |
|             2071210 | Fixed in Release: 4.17.0                                                                                                                                   |
|             2154936 | Description: mst version returns an incorrect string: mst, MFT_VERSION_STR built on TOOLS_BUILD_TIME + Git SHA Hash: TOOLS_GIT_SHA                         |
|             2154936 | Keywords: mst                                                                                                                                              |
|             2154936 | Discovered in Version: 4.14.2                                                                                                                              |
|             2154936 | Fixed in Release: 4.17.0                                                                                                                                   |
|             2224507 | Description: mstint is currently not in ConnectX-6 Lx adapter cards.                                                                                       |
|             2224507 | Keywords: mstint                                                                                                                                           |
|             2224507 | Discovered in Version: 4.15.0                                                                                                                              |
|             2224507 | Fixed in Release: 4.17.0                                                                                                                                   |
|             2183083 | Description: MFT tools do not support using combined short ags without a separation between them. For example: Not recommended: -emc Recommended: -e -m -c |
|             2183083 | Keywords: Short ags                                                                                                                                        |
|             2183083 | Discovered in Version: 4.16.0                                                                                                                              |
|             2183083 | Fixed in Release: 4.17.0                                                                                                                                   |
|             2391274 | Description: mlxfwreset is not supported in SmartNIC devices.                                                                                              |
|             2391274 | Keywords: mlxfwreset, SmartNIC devices.                                                                                                                    |
|             2391274 | Discovered in Version: 4.16.3                                                                                                                              |
|             2391274 | Fixed in Release: 4.17.0                                                                                                                                   |
|             2060223 | Description: Performing a driver restart while burning the rmware results in rmware burning failure, and occasionally in device being inaccessible.        |

|   Internal Ref. No. | Issue                                                                                                                                                        |
|---------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
|                     | Keywords: Firmware burning, driver restart                                                                                                                   |
|                     | Discovered in Version: 4.15.0                                                                                                                                |
|                     | Fixed in Release: 4.17.0                                                                                                                                     |
|             2200381 | Description: CPLDUPDATE tool cannot work with both GPIO and rmware modes enabled on NVIDIA Spectrum-3 switches.                                              |
|             2200381 | Keywords: CPLDUPDATE                                                                                                                                         |
|             2200381 | Discovered in Version: 4.16.0                                                                                                                                |
|             2200381 | Fixed in Release: 4.17.0                                                                                                                                     |
|             2439595 | Description: Updated the following libraries versions: OpenSSL to version 1.1.1i Curl to version 7.75.0 tcl to version 8.6.11 SQLite to version 3.33.0       |
|             2439595 | Keywords: Libraries                                                                                                                                          |
|             2439595 | Discovered in Version: 4.16.1                                                                                                                                |
|             2439595 | Fixed in Release: 4.16.3                                                                                                                                     |
|             2400106 | Description: Added support for signing kernel modules on Ubuntu/Debian                                                                                       |
|             2400106 | Keywords: Secure boot                                                                                                                                        |
|             2400106 | Discovered in Version: 4.16.0                                                                                                                                |
|             2400106 | Fixed in Release: 4.16.1                                                                                                                                     |
|             2297524 | Description: Fixed an issue that caused lifecycle to be wrongly reported in ConnectX-6 adapter cards.                                                        |
|             2297524 | Keywords: lifecycle, Connectx-6                                                                                                                              |
|             2297524 | Discovered in Version: 4.14.0-105                                                                                                                            |
|                     | Fixed in Release: 4.16.0                                                                                                                                     |
|             2319179 | Description: Fixed an issue that caused HMAC not to be written in livesh. Note: HMAC is now supported only from the Arm side and only if not in secure mode. |

|   Internal Ref. No. | Issue                                                                                                                                                                                                                                                                                                                                                        |
|---------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|                     | Keywords: mlxlink                                                                                                                                                                                                                                                                                                                                            |
|                     | Discovered in Version: 4.14.0-105                                                                                                                                                                                                                                                                                                                            |
|                     | Fixed in Release: 4.16.0                                                                                                                                                                                                                                                                                                                                     |
|             2084837 | Description: Setting the speeds (50GbE and 100GbE) for the new devices (Connect-X 6 and above, Quantum switches and above) requires specifying the number of lanes for the speed: mlxlink -d <dev> --speeds [50G_2X &#124; 50G_1X &#124; 100G_2X &#124; 100G_4X] For PRBS mode, to work with PAM4 speeds, use the same speed naming for (50GbE, and 100GbE). |
|             2084837 | Keywords: mlxlink                                                                                                                                                                                                                                                                                                                                            |
|             2084837 | Discovered in Version: 4.14.0-105                                                                                                                                                                                                                                                                                                                            |
|             2084837 | Fixed in Release: 4.16.0                                                                                                                                                                                                                                                                                                                                     |
|             2125012 | Description: In case a device enters the livesh mode and all the information on the ash including write-protected manufacturing information is lost, int might not be able to recover the device.                                                                                                                                                            |
|             2125012 | Keywords: int                                                                                                                                                                                                                                                                                                                                                |
|             2125012 | Discovered in Version: 4.14.0-105                                                                                                                                                                                                                                                                                                                            |
|             2125012 | Fixed in Release: 4.16.0                                                                                                                                                                                                                                                                                                                                     |
|             2137820 | Description: Running the int query in parallel with the mst stop "- force" ag might cause the device to get into an undened state and may require a power cycle to resolve the issue.                                                                                                                                                                        |
|             2137820 | Keywords: int                                                                                                                                                                                                                                                                                                                                                |
|             2137820 | Discovered in Version: 4.14.2                                                                                                                                                                                                                                                                                                                                |
|             2137820 | Fixed in Release: 4.16.0                                                                                                                                                                                                                                                                                                                                     |
|             2151018 | Description: Occasionally, when burning MFA2 using int, it might get stuck if in the middle of the process mlxfwreset is executed.                                                                                                                                                                                                                           |
|             2151018 | Keywords: MFA2, int                                                                                                                                                                                                                                                                                                                                          |
|             2151018 | Discovered in Version: 4.15.0                                                                                                                                                                                                                                                                                                                                |
|             2151018 | Fixed in Release: 4.16.0                                                                                                                                                                                                                                                                                                                                     |
|             2234042 | Description: Running CPLD on a remote device might take a very long time due to TCP transactions processing time.                                                                                                                                                                                                                                            |

|   Internal Ref. No. | Issue                                                                                                                                                                                                                                       |
|---------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|                     | Keywords: cpldupdate                                                                                                                                                                                                                        |
|                     | Discovered in Version: 4.15.0                                                                                                                                                                                                               |
|                     | Fixed in Release: 4.16.0                                                                                                                                                                                                                    |
|             2193807 | Description: Cable rmware burning capability is not supported.                                                                                                                                                                              |
|             2193807 | Keywords: mlxcables                                                                                                                                                                                                                         |
|             2193807 | Discovered in Version: 4.15.0                                                                                                                                                                                                               |
|             2193807 | Fixed in Release: 4.16.0                                                                                                                                                                                                                    |
|             2248709 | Description: Burning tools cannot burn over mtusb interface, the tool will exit with the following error "mf object is NULL".                                                                                                               |
|             2248709 | Keywords: mstusb, burning tools                                                                                                                                                                                                             |
|             2248709 | Discovered in Version: 4.15.0                                                                                                                                                                                                               |
|             2248709 | Fixed in Release: 4.16.0                                                                                                                                                                                                                    |
|             2319984 | Description: Fixed an issue that caused the margin scan to fail with the following message: Eye scan not completed.                                                                                                                         |
|             2319984 | Keywords: mlxlink                                                                                                                                                                                                                           |
|             2319984 | Discovered in Version: 4.15.0                                                                                                                                                                                                               |
|             2319984 | Fixed in Release: 4.16.0                                                                                                                                                                                                                    |
|             1683637 | Description: Fixed an issue that prevented mlxfwstress from turning ON stress types when two stress types conicted with each other. In this case, using 'ALL' with 'on' operation resulted in mlxfwstress choosing to run only one of them. |
|             1683637 | Keywords: mlxfwstress                                                                                                                                                                                                                       |
|             1683637 | Discovered in Version: 4.15.0                                                                                                                                                                                                               |
|             1683637 | Fixed in Release: 4.16.0                                                                                                                                                                                                                    |
|             2259628 | Description: Wrong supported cable speed is displayed when using cable with P/N MCP2M00-A01A on a BlueField device.                                                                                                                         |
|             2259628 | Keywords: BlueField, cables                                                                                                                                                                                                                 |
|             2259628 | Discovered in Version: 4.15.0                                                                                                                                                                                                               |
|             2259628 | Fixed in Release: 4.16.0                                                                                                                                                                                                                    |

|   Internal Ref. No. | Issue                                                                                                             |
|---------------------|-------------------------------------------------------------------------------------------------------------------|
|             2288076 | Description: Fixed an issue that caused the device to be inaccessible for 3 minutes when applied bad tokens.      |
|             2288076 | Keywords: mlxcong                                                                                                 |
|             2288076 | Discovered in Version: 4.15.1                                                                                     |
|             2288076 | Fixed in Release: 4.16.0                                                                                          |
|             2287949 | Description: Hardware Security Module (HSM) capability is supported in secure rmware only and not in secure boot. |
|             2287949 | Keywords: HSM, secure rmware, secure boot                                                                         |
|             2287949 | Discovered in Version: 4.15.0                                                                                     |
|             2287949 | Fixed in Release: 4.16.0                                                                                          |
|             2234042 | Description: Fixed an issue that resulted in a long CPLD running time.                                            |
|             2234042 | Keywords: Installation                                                                                            |
|             2234042 | Discovered in Version: 4.14.1                                                                                     |
|             2234042 | Fixed in Release: 4.15.0                                                                                          |
|             1885535 | Description: Fixed deb installation in chroot environment.                                                        |
|             1885535 | Keywords: Installation                                                                                            |
|             1885535 | Discovered in Version: 4.14.1                                                                                     |
|             1885535 | Fixed in Release: 4.15.0                                                                                          |
|             2153427 | Description: mlxlink cable commands do not work on FreeBSD 13.0- CURRENT OS.                                      |
|             2153427 | Keywords: mlxlink                                                                                                 |
|             2153427 | Discovered in Version: 4.14.2                                                                                     |
|             2153427 | Fixed in Release: 4.15.0                                                                                          |
|             2176654 | Description: Fixed an issue that resulted in port split query failure on a switch with P/N MSN4600-CS2RO.         |
|             2176654 | Keywords: Port split                                                                                              |
|             2176654 | Discovered in Version: 4.14.4                                                                                     |
|             2176654 | Fixed in Release: 4.15.0                                                                                          |
|             2123421 | Description: Enabled the test mode while the port was disabled (unplugged cable).                                 |

| Internal Ref. No.   | Issue                                                                                                                                                                                            |
|---------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|                     | Keywords: mlxlink                                                                                                                                                                                |
|                     | Discovered in Version: 4.14.0-105                                                                                                                                                                |
|                     | Fixed in Release: 4.14.2                                                                                                                                                                         |
| 2113431             | Description: Fixed an issue that resulted in missing eld (ob_leva) while setting the serdes_tx parameters.                                                                                       |
| 2113431             | Keywords: mlxlink                                                                                                                                                                                |
| 2113431             | Discovered in Version: 4.14.0-105                                                                                                                                                                |
| 2113431             | Fixed in Release: 4.14.1                                                                                                                                                                         |
| 1918749             | Description: mlxlink tool displays a wrong speed when using ETH cables on ConnectX-6 adapter cards.                                                                                              |
| 1918749             | Keywords: mlxlink                                                                                                                                                                                |
| 1918749             | Discovered in Version: 4.13.0                                                                                                                                                                    |
| 1918749             | Fixed in Release: 4.14.0-105                                                                                                                                                                     |
| 1895525             | Description: If MFT is not installed via the standard installer, MLNX_WINMFT must be set manually to point to the MFT path.                                                                      |
| 1895525             | Keywords: MFT installation                                                                                                                                                                       |
| 1895525             | Discovered in Version: 4.13.0                                                                                                                                                                    |
| 1895525             | Fixed in Release: 4.14.0-105                                                                                                                                                                     |
| 795705              | Description: Fixed an issue that prevented mlxburn from reading the VPD on ppc64/ppc64le machines where the device shared the same B:D:F address with another PCI device on dierent PCI domains. |
| 795705              | Keywords: VPD, ppc64/ppc64le machines                                                                                                                                                            |
| 795705              | Discovered in Version: 4.4.0                                                                                                                                                                     |
| 795705              | Fixed in Release: 4.13.3                                                                                                                                                                         |
| 1608671/15234 43    | Description: mlxfwmanager "-download" command is currently not functional on PPC64/PPC64le and aarch64 platforms.                                                                                |
| 1608671/15234 43    | Keywords: mlxfwmanager, PPC64/PPC64le/aarch64                                                                                                                                                    |
| 1608671/15234 43    | Discovered in Version: 4.11.0                                                                                                                                                                    |

|   Internal Ref. No. | Issue                                                                                                                                                                                                                                                                |
|---------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|             1599465 | Description: Fixed an issue that resulted in mlxfwreset failure when running it on an AMD processor.                                                                                                                                                                 |
|             1599465 | Keywords: mlxfwreset, AMD processor                                                                                                                                                                                                                                  |
|             1599465 | Discovered in Version: 4.11.0                                                                                                                                                                                                                                        |
|             1599465 | Fixed in Release: 4.13.0                                                                                                                                                                                                                                             |
|             1655224 | Description: Decreased mstint query timeout from 80 seconds to 8 seconds. In case the tool does not get a response from the device after 8 seconds, the following error message is displayed: "Cannot open Device: /dev/mst/mt4117_pciconf0. Resource unavailable" . |
|             1655224 | Keywords: mstint query                                                                                                                                                                                                                                               |
|             1655224 | Discovered in Version: 4.11.0                                                                                                                                                                                                                                        |
|             1655224 | Fixed in Release: 4.12.0                                                                                                                                                                                                                                             |
|             1307423 | Description: Execution of the mlxfwreset utility on a device with VFs congured may take longer than expected to be completed.                                                                                                                                        |
|             1307423 | Keywords: mlxfwreset                                                                                                                                                                                                                                                 |
|             1307423 | Discovered in Version: 4.9.0                                                                                                                                                                                                                                         |
|             1307423 | Fixed in Release: 4.11.0                                                                                                                                                                                                                                             |
|             1316844 | Description: fwtrace is correctly not functional on PPC machines when the driver is loaded with rmware v 1x.22.1002.                                                                                                                                                 |
|             1316844 | Keywords: fwtrace, PPC                                                                                                                                                                                                                                               |
|             1316844 | Discovered in Version: 4.9.0                                                                                                                                                                                                                                         |
|             1316844 | Fixed in Release: 4.11.0                                                                                                                                                                                                                                             |
|             1338958 | Description: mlxfwreset is not supported in Socket Direct devices on Power platforms.                                                                                                                                                                                |
|             1338958 | Keywords: mlxfwreset, Power, Socket Direct                                                                                                                                                                                                                           |
|             1338958 | Discovered in Version: 4.10.0                                                                                                                                                                                                                                        |
|             1338958 | Fixed in Release: 4.11.0                                                                                                                                                                                                                                             |
|             1406842 | Description: MFT tools run slower on Blueeld devices. Firmware burning may take up to 20 minutes.                                                                                                                                                                    |
|             1406842 | Keywords: BlueField, rmware burn                                                                                                                                                                                                                                     |

| Internal Ref. No.   | Issue                                                                                                                                                                          |
|---------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|                     | Discovered in Version: 4.10.0                                                                                                                                                  |
|                     | Fixed in Release: 4.11.0                                                                                                                                                       |
| 1335391             | Description: FW-reset for PPC Socket Direct is currently functional on Power9 InniBand setups only. The Minimum skiboot is: OPAL skiboot- v5.9-240-g081882690163               |
|                     | Keywords: mlxfwreset                                                                                                                                                           |
|                     | Discovered in Version: 4.9.0                                                                                                                                                   |
|                     | Fixed in Release: 4.11.0                                                                                                                                                       |
| 1356238             | Description: Fixed an issue that caused the MFT tools' execution runtime in Windows OS to be longer than expected. e.g fastfwreset took up to 5 seconds to complete execution. |
|                     | Keywords: General, MFT tools                                                                                                                                                   |
|                     | Discovered in Version: 4.9.0                                                                                                                                                   |
|                     | Fixed in Release: 4.11.0                                                                                                                                                       |
|                     | Description: Running the mlxcable tool in parallel on the same device (cable) may result in failure.                                                                           |
| 1056570/            | Keywords: mlxcable                                                                                                                                                             |
| 1058462             | Discovered in Version: 4.7.0                                                                                                                                                   |
|                     | Fixed in Release: 4.11.0                                                                                                                                                       |
|                     | Description: Occasionally, when running mlxfwreset in Windows platforms, it may cause the device to malfunction during the reset process.                                      |
| 1321724             | Keywords: mlxfwreset                                                                                                                                                           |
|                     | Discovered in Version: 4.9.0                                                                                                                                                   |
|                     | Fixed in Release: 4.10.0                                                                                                                                                       |
|                     | Description: Fixed an issue that caused mlxburn to fail generating a binary image in Windows.                                                                                  |
| 1315138             | Keywords: Image generation                                                                                                                                                     |
|                     | Discovered in Version: 4.9.0                                                                                                                                                   |
|                     | Fixed in Release: 4.10.0                                                                                                                                                       |

| Internal Ref. No.   | Issue                                                                                                                                                                     |
|---------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1350622             | Description: Fixed an issue that prevented the driver from starting on a PPC platforms when used the mlxfwreset tool.                                                     |
| 1350622             | Keywords: mlxfwreset                                                                                                                                                      |
| 1350622             | Discovered in Version: 4.9.0                                                                                                                                              |
| 1350622             | Fixed in Release: 4.10.0                                                                                                                                                  |
| 1213983             | Description: Connect-IB function per port (FPP_EB) is not exposed at mlxcong.                                                                                             |
| 1213983             | Keywords: mlxfwreset, Connect-IB                                                                                                                                          |
| 1213983             | Discovered in Version: 4.7.0                                                                                                                                              |
| 1213983             | Fixed in Release: 4.9.0                                                                                                                                                   |
| 540511              | Description: If an unexpected shutdown occurs after running the rmware update package (UPMF) in Windows, 'mst status' may not show any devices when the machine comes up. |
| 540511              | Keywords: mst                                                                                                                                                             |
| 540511              | Discovered in Version: 4.0.0                                                                                                                                              |
| 540511              | Fixed in Release: 4.8.0                                                                                                                                                   |
| 554872              | Description: FreeBSD PCI access API is currently not supported.                                                                                                           |
| 554872              | Keywords: mlxburn                                                                                                                                                         |
| 554872              | Discovered in Release: 4.0.0                                                                                                                                              |
| 554872              | Fixed in Release: 4.8.0                                                                                                                                                   |
| 1064918/ 1069102    | Description: mlxfwreset does not load the rmware properly on a Socket-Direct card.                                                                                        |
| 1064918/ 1069102    | Keywords: mlxfwreset                                                                                                                                                      |
| 1064918/ 1069102    | Discovered in Release: 4.7.0                                                                                                                                              |
| 1064918/ 1069102    | Fixed in Release: 4.8.0                                                                                                                                                   |
| 1041544/ 1041545    | Description: When the port is set with NO FEC, the Raw Errors Counters will always show 0.                                                                                |
| 1041544/ 1041545    | Keywords: mlxlink, Raw Errors Counters                                                                                                                                    |
| 1041544/ 1041545    | Discovered in Release: 4.7.0                                                                                                                                              |
| 1041544/ 1041545    | Fixed in Release: 4.8.0                                                                                                                                                   |

| Internal Ref. No.               | Issue                                                                                                               |
|---------------------------------|---------------------------------------------------------------------------------------------------------------------|
| 1097425                         | Description: mlxfwmanager does not handle Socket Direct adapters correctly.                                         |
| 1097425                         | Keywords: mlxfwmanager                                                                                              |
| 1097425                         | Discovered in Release: 4.7.0                                                                                        |
| 1097425                         | Fixed in Release: 4.8.0                                                                                             |
| 676539                          | Description: mlxuptime and mget_temp are not working against INBAND ConnectX-4/ ConnectX-4 Lx devices.              |
| 676539                          | Keywords: mlxuptime                                                                                                 |
| 676539                          | Discovered in Release: 4.4.0                                                                                        |
| 676539                          | Fixed in Release: 4.7.0                                                                                             |
| 955525                          | Description: Image generation fails when generating a ConnectX-5 image on FreeBSD12- CURRENT.                       |
| 955525                          | Keywords: ConnectX-5, image generation, FreeBSD12-CURRENT                                                           |
| 955525                          | Discovered in Release: 4.6.0                                                                                        |
| 955525                          | Fixed in Release: 4.7.0                                                                                             |
| 907531                          | Description: mlxfwreset is not functional on MultiHost and Socket Direct NICs.                                      |
| 907531                          | Keywords: mlxfwreset                                                                                                |
| 907531                          | Discovered in Release: 4.6.0                                                                                        |
| 907531                          | Fixed in Release: 4.7.0                                                                                             |
| 969322/ 969566                  | Description: mlxfwreset may fail to reset the device on Ubuntu PPC64LE systems when multiple kernels are installed. |
| 969322/ 969566                  | Keywords: kernel module, mlxfwreset, Ubuntu PPC64LE                                                                 |
| 969322/ 969566                  | Discovered in Release: 4.6.0                                                                                        |
| 969322/ 969566                  | Fixed in Release: 4.7.0                                                                                             |
| 759915/ 778296/ 854084/ 795109/ | Description: Segmentation fault may occur in fwtrace on RedHat 6.5 and 6.7 systems.                                 |
| 759915/ 778296/ 854084/ 795109/ | Keywords: fwtrace                                                                                                   |
| 759915/ 778296/ 854084/ 795109/ | Discovered in Release: 4.4.0                                                                                        |
| 759915/ 778296/ 854084/ 795109/ | Fixed in Release: 4.7.0                                                                                             |

| Internal Ref. No.      | Issue                                                                                                                                                                          |
|------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 795226/ 795657/ 862607 | Description: Occasionally, MFT tools (driver mode) do not function after running mlxfwreset in PowerPC machines.                                                               |
| 795226/ 795657/ 862607 | Keywords: mlxfwreset                                                                                                                                                           |
| 795226/ 795657/ 862607 | Discovered in Release: 4.4.0                                                                                                                                                   |
| 795226/ 795657/ 862607 | Fixed in Release: 4.6.0                                                                                                                                                        |
| 795028/ 795705         | Description: mlxburn fails to read VPD on machines where the device shares the same B:D:F address with another PCI device on dierent PCI domains                               |
| 795028/ 795705         | Keywords: mlxburn                                                                                                                                                              |
| 795028/ 795705         | Discovered in Release: 4.4.0                                                                                                                                                   |
| 795028/ 795705         | Fixed in Release: 4.6.0                                                                                                                                                        |
| 385113                 | Description: Reading the VPD using the '-vpd_rw' ag or programing the VPD may take up to 5 mins.                                                                               |
| 385113                 | Keywords: mlxburn                                                                                                                                                              |
| 385113                 | Discovered in Release: 3.7.0                                                                                                                                                   |
| 385113                 | Fixed in Release: 4.6.0                                                                                                                                                        |
| 795756/ 795916         | Description: mlxfwreset disables and enables all Mellanox devices' Network Interfaces when resetting the rmware on a device that at least one of its network interfaces is up. |
| 795756/ 795916         | Keywords: mlxfwreset                                                                                                                                                           |
| 795756/ 795916         | Discovered in Release: 4.4.0                                                                                                                                                   |
| 795756/ 795916         | Fixed in Release: 4.5.0                                                                                                                                                        |
| 795479/ 795521         | Description: Running mlxfwreset against OEM devices may enter the device to a undened state.                                                                                   |
| 795479/ 795521         | Keywords: mlxfwreset                                                                                                                                                           |
| 795479/ 795521         | Discovered in Release: 4.4.0                                                                                                                                                   |
| 795479/ 795521         | Fixed in Release: 4.5.0                                                                                                                                                        |
| 697509                 | Description: PPTT and PPRT registers are not supported in switches.                                                                                                            |
| 697509                 | Keywords: mlxreg                                                                                                                                                               |
| 697509                 | Discovered in Release: 4.3.0                                                                                                                                                   |

| Internal Ref. No.   | Issue                                                                                                                                 |
|---------------------|---------------------------------------------------------------------------------------------------------------------------------------|
| 757651/ 778451      | Fixed in Release: 4.5.0                                                                                                               |
| 757651/ 778451      | Description: Fixed an issue causing the mlxcables tool to show wrong temperature value when querying the cable several times in loop. |
| 757651/ 778451      | Keywords: mlxcables                                                                                                                   |
| 757651/ 778451      | Discovered in Release: 4.4.0                                                                                                          |
| 757651/ 778451      | Fixed in Release: 4.5.0                                                                                                               |

## User Manual Revision History

| Revisi on   | Date              |                                                                                                                                                                                                                                                                                                  |
|-------------|-------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4.27.0      | February 8, 2023  | Added Bifurcation Conguration under mlxcong - Changing Device Conguration Tool.                                                                                                                                                                                                                  |
| 4.26.1      | December 14, 2023 | No changes to the User Manual.                                                                                                                                                                                                                                                                   |
| 4.26.0      | November 6, 2023  | Updated: mlxdpa - DPA Applications Sign Tool mlxcong - Changing Device Conguration Tool                                                                                                                                                                                                          |
| 4.25.1      | October 22, 2023  | Added: Advance Options to "Generating an XML Template for the Congurations" under mlxcong Commands.                                                                                                                                                                                              |
| 4.25.0      | August 10, 2023   | Updated: Cable Burn Command Running CMIS Firmware Upgrade Flow for Supported Cables under Burning a Firmware Image. mlxdpa - DPA Applications Sign Tool mlxfwreset - Loading Firmware on 5th Generation Devices Tool fwtrace Utility mlxtrace Utility resourcedump Utility resourceparse Utility |

| Revisi on   | Date             |                                                                                                                                                                                                                                                                                                                                                                |
|-------------|------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|             |                  | mst Synopsis - Windows under Windows. mst Synopsis - VMware under VMware ESXi. mst Synopsis - FreeBSD under FreeBSD. mst Synopsis - Linux under Linux. Added: mlxcableimgen - Cable Firmware Image Wrapper Generation Tool under Firmware Generation, Conguration, and Update Tools.                                                                           |
| 4.24.0      | May 4, 2023      | Updated: mlxprivhost - NIC Conguration by the Host Restriction Tool (Zero Trust Mode) Examples of mlxfwreset Usage mlxtokengenerator Synopsis Using mlxcong to Split a Port in a Remotely Managed Switch int - Firmware Burning Tool mlxlink Utility mlxfwstress Utility mstdump Utility Added: Burning/Querying a Component under int - Firmware Burning Tool |
| 4.23.0      | January 31, 2023 | Updated: resourcedump Utility resourceparse fwtrace Utility mlxtrace Utility Burning a Firmware Image Verifying the Firmware Image Added: mlxdpa - DPA Applications Sign Tool Added "MFTshell" under User Manual.                                                                                                                                              |

| Revisi on   | Date             |                                                                                                                                                                                                                        |
|-------------|------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4.22.0      | October 31, 2022 | In the mlxlink Utility chapter: Updated: Margin Scan Tool RX Error Injection Module PRBS Test Mode Tool Usage with NIC vs. Switch (-p Flag) Added: PCIE Error Injection                                                |
| 4.22.0      | October 31, 2022 | In the mlxfwreset - Loading Firmware on 5th Generation Devices Tool chapter added mlxfwreset for Switch Devices.                                                                                                       |
| 4.22.0      | October 31, 2022 | Added a note in resourcedump Utility.                                                                                                                                                                                  |
| 4.21.0      | July 31, 2022    | Updated mlxfwreset - Loading Firmware on 5th Generation Devices Tool, added "mlxfwreset after Changing Congurations using mlxcong".                                                                                    |
| 4.21.0      | July 31, 2022    | Updated Burning a Firmware Image, added "Querying Vendor Specic Firmware Information from a NVIDIA AOC / Transceiver".                                                                                                 |
| 4.21.0      | July 31, 2022    | Updated the "-l &#124;--loopback <loopback> " description in mlxlink Utility.                                                                                                                                          |
| 4.21.0      | July 31, 2022    | Added "-mem_access" ag to fwtrace Utility                                                                                                                                                                              |
| 4.21.0      | July 31, 2022    | Added the "-noddr" and "-mmap" ags to 2024-10-21_05-55- 27_itrace Utility                                                                                                                                              |
| 4.21.0      | July 31, 2022    | Removed the following ags: vpd_prog_rw<rw-keywords-le> &-vpd_set_keyword <keywordassignment> from mlxburn - Firmware Image Generator and Burner                                                                        |
| 4.21.0      | July 31, 2022    | mlxtokengenerator - Token Creation Tool added new section.                                                                                                                                                             |
| 4.20.0      | April 30, 2022   | Updated mlxlink commands, added cable operations. Updated mlxprivhost, added Embedded Arm CPU options. Updated resourcedump Utility, added the "-mem" key. Updated Create Tokens for Secure Firmware and NV LifeCycle. |
| 4.18.1      | January 16, 2022 | Added section Tool Usage on NVIDIA Quantum-2 NDR Switch Systems                                                                                                                                                        |

| Revisi on   | Date              |                                                                                                                                                                                                                                                                                                                                                                               |
|-------------|-------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 4.18.0      | November 30, 2021 | Updated section mlxlink Utility: Added "--tx_prbs <tx_prbs_mode>" & "--rx_prbs <rx_prbs_mode>" ags Added "--amber_collect" ag                                                                                                                                                                                                                                                 |
| 4.17.0      | June 30, 2021     | Updated section Querying the Firmware Image, added Secure-boot attributes. Updated section mlxprivhost. Updated section Burning a Firmware Image, added the " --activate_delay_sec <timeout in seconds>" ag. Updated section mlxlink, added " --fom_measurement <eye>" ag.                                                                                                    |
| 4.16.3      | March 31, 2021    | Updated section mlxfwreset Updated section mlxlink: added FEC errors' histogram                                                                                                                                                                                                                                                                                               |
| 4.16.2      | March 01, 2021    | Added section RX Error Injection Added section Hardware Security Module (HSM) Added section Secure Boot Updated section mlxcong create_conf Command Updated section int - Firmware Burning Tool: added the --openssl_engine <engine name>, --openssl_key_id <key> and rsa_sign ags Updated section mlxcong: added -eng&#124;--openssl_engine and -k&#124;-open_ssl_key_id ags |
| 4.16.1      | February 08, 2021 | No changes to the User Manual.                                                                                                                                                                                                                                                                                                                                                |
| 4.16.0      | January 04, 2020  | Added section stedump Utility Added section Cable Firmware Update (In-Field-Firmware- Update) Updated section mlxcong: added get_raw ag Updated section mlxprivhost: added the q,query ags Updated section mlxlink: added the --invert_tx_polarity & --invert_rx_polarity                                                                                                     |

| Revisi on   | Date               |                                                                                                                                                                                                                                                                                                    |
|-------------|--------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|             |                    | ags Updated section Margin Scan Tool                                                                                                                                                                                                                                                               |
| 4.15.1      | September 15, 2020 | Updated section mlxlink: added Margin Scan for PCIe Link. Updated mlxmdio Utility Uopated int - Firmware Burning Tool                                                                                                                                                                              |
| 4.15.0      | July 31, 2020      | Updated the following sections: mlxlink mlxfwreset mlxcables: Removed the following ags: -u&#124;--update, - i&#124;--image-le <FileName>, f&#124;-force, --yes, --no                                                                                                                              |
| 4.14.4      | May 31, 2020       | No changes to the User Manual.                                                                                                                                                                                                                                                                     |
| 4.14.2      | April 30, 2020     | Added section resourceparse Utility Updated section mlxlink Utility                                                                                                                                                                                                                                |
| 4.14.0      | February 28, 2020  | Added section Burning the MFA2 Images Updated section MFT Supported Congurations and Parameters, added BOOT_INTERRUPT_DIS                                                                                                                                                                          |
| 4.13.3      | December 12, 2019  | Added a new registry key to mlxreg Utility Added the following section: Comparing the Binary Image                                                                                                                                                                                                 |
| 4.13.0      | September 26, 2019 | Added the "DYNAMIC_VF_MSIX_TABLE" parameter, see MFT Supported Congurations and Parameters Updated the following sections: .mlxlink Utility v4.18.1. Added a new subsection Tool Usage on Quantum HDR Switch Systems with Split Ports mlxfwreset - Loading Firmware on 5th Generation Devices Tool |
| 4.12.0      | April 30, 2019     | Updated the following sections: mlxfwmanager - Firmware Update and Query Tool: Added the following options:                                                                                                                                                                                        |

| Revisi on   | Date       |                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                 |
|-------------|------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
|             |            | " --download-type Type" and " --ssl-certicate Certicate" int - Firmware Burning Tool: Added the following options: " -qq ", " -low_cpu " and "-ashed_version" mlxburn - Firmware Image Generator and Burner: Added the following options: " [-gb_bin_le <gb_bin_le>]" " -striped_image " " -vsd <string> " Updated the " -dev_type <mellanox-device- number>" option description Updated the "Additional mlxburn Options" mlxlink Utility: Added the following options: " --depth <depth>", " --pcie_index <pcie_index> ", and " --node <node>" fwtrace Utility: Added the following options: " --gvmi " and " --ignore_old_events " Using mlxcong to Split a Port in a Remotely Managed Switch |
| 4.11.0      | March 2019 | Converted to online html format; some reorganization.                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |

## Document Conventions and Related Documents

## Abbreviations and Acronyms

| Term                                | Description                                                                                                                                                    |
|-------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------|
| MFT                                 | NVIDIA ® Firmware tools                                                                                                                                        |
| MST                                 | Software tools and it is the name of the script that starts/stops the driver used by MFT tools                                                                 |
| mlx                                 | Extension of the text rmware le which contains all the rmware content                                                                                          |
| ini                                 | Extension of the rmware conguration le which is in INI format and contains card specic congurations.                                                           |
| bin                                 | Extension of the binary rmware le which is a combination of INI and mlx le                                                                                     |
| MFA                                 | Extension of the a rmware le that contains several binary les of rmware for dierent cards/boards                                                               |
| 4th Generation ICs/ Group I of ICs  | Contains the following devices: ConnectX-3 ConnectX-3 Pro                                                                                                      |
| 5th Generation ICs/ Group II of ICs | Contains the following devices and newer: Connect-IB Switch-IB Switch-IB 2 NVIDIA Spectrum NVIDIA Spectrum-2 ConnectX-4 ConnectX-4 Lx ConnectX-5 ConnectX-5 Ex |

| Term   | Description                               |
|--------|-------------------------------------------|
|        | ConnectX-6 ConnectX-6 Dx NVIDIA BlueField |

## Reference Documents and Downloads

| Reference Documents and Downloads   | Location                                                            |
|-------------------------------------|---------------------------------------------------------------------|
| MFT web page                        | https://network.nvidia.com/products/adapter- software/rmware-tools/ |
| Firmware Release Notes              | https://docs.nvidia.com/networking/category/adapterfw               |
| MLNX_OFED                           | https://docs.nvidia.com/networking/category/mlnxofedi b             |
| WinOF/WinOF-2                       | https://docs.nvidia.com/networking/category/winof2                  |
| VMware                              | https://docs.nvidia.com/networking/category/vmwarees xiasyncdrivers |
| FreeBSD                             | https://docs.nvidia.com/networking/category/freebsd                 |

## Legal Notices and 3rd Party Licenses

The following are the drivers' software, tools and HCA rmware legal notices and 3rd party licenses.

The following are the drivers' software, tools and HCA rmware legal notices and 3rd party licenses.

| Product     | Version       | Legal Notices and 3rd Party Licenses             |
|-------------|---------------|--------------------------------------------------|
| Firmware    | xx.43.1000    | HCA Firmware EULA 3rd Party Unify Notice License |
| MLNX_OFED   | 24.10-0.7.0.0 | License 3rd Part Notice                          |
| MFT FreeBSD | 4.30.0-139    | 3rd Party Notice License                         |
| MFT Linux   | 4.30.0-139    | 3rd Party Notice License                         |
| MFT VMware  | 4.30.0-139    | 3rd Party Notice License                         |
| MFT Windows | 4.30.0-139    | 3rd Party Notice License                         |

## Notice

This  document  is  provided  for  information  purposes  only  and  shall  not  be  regarded  as  a  warranty  of  a  certain functionality, condition, or quality of a product. NVIDIA Corporation ('NVIDIA') makes no representations or warranties, expressed or implied, as to the accuracy or completeness of the information contained in this document and assumes no  responsibility  for  any  errors  contained  herein.  NVIDIA  shall  have  no  liability  for  the  consequences  or  use  of  such information  or  for  any  infringement  of  patents  or  other  rights  of  third  parties  that  may  result  from  its  use.  This document is not a commitment to develop, release, or deliver any Material (dened below), code, or functionality.

NVIDIA reserves the right to make corrections, modications, enhancements, improvements, and any other changes to this document, at any time without notice.

Customer should obtain the latest relevant information before placing orders and should verify that such information is current and complete.

NVIDIA products are sold subject to the NVIDIA standard terms and conditions of sale supplied at the time of order acknowledgement, unless otherwise agreed in an individual sales agreement signed by authorized representatives of NVIDIA and customer ('Terms of Sale'). NVIDIA hereby expressly objects to applying any customer general terms and conditions with regards to the purchase of the NVIDIA product referenced in this document. No contractual obligations are formed either directly or indirectly by this document.

NVIDIA products are not designed, authorized, or warranted to be suitable for use in medical, military, aircraft, space, or life  support  equipment,  nor  in  applications  where  failure  or  malfunction  of  the  NVIDIA  product  can  reasonably  be expected  to  result  in  personal  injury,  death,  or  property  or  environmental  damage.  NVIDIA  accepts  no  liability  for inclusion and/or use of NVIDIA products in such equipment or applications and therefore such inclusion and/or use is at customer's own risk.

NVIDIA makes no representation or warranty that products based on this document will be suitable for any specied use. Testing of all parameters of each product is not necessarily performed by NVIDIA. It is customer's sole responsibility to  evaluate  and  determine  the  applicability  of  any  information  contained  in  this  document,  ensure  the  product  is suitable and t for the application planned by customer, and perform the necessary testing for the application in order to avoid a default of the application or the product. Weaknesses in customer's product designs may aect the quality and reliability of the NVIDIA product and may result in additional or dierent conditions and/or requirements beyond those contained in this document. NVIDIA accepts no liability related to any default, damage, costs, or problem which may be based on or attributable to: (i) the use of the NVIDIA product in any manner that is contrary to this document or (ii) customer product designs.

No license, either expressed or implied, is granted under any NVIDIA patent right, copyright, or other NVIDIA intellectual property right under this document. Information published by NVIDIA regarding third-party products or services does not constitute a license from NVIDIA to use such products or services or a warranty or endorsement thereof. Use of such information may require a license from a third party under the patents or other intellectual property rights of the third party, or a license from NVIDIA under the patents or other intellectual property rights of NVIDIA.

Reproduction  of  information  in  this  document  is  permissible  only  if  approved  in  advance  by  NVIDIA  in  writing, reproduced without alteration and in full compliance with all applicable export laws and regulations, and accompanied by all associated conditions, limitations, and notices.

THIS DOCUMENT AND ALL NVIDIA DESIGN SPECIFICATIONS, REFERENCE BOARDS, FILES, DRAWINGS, DIAGNOSTICS, LISTS,  AND OTHER DOCUMENTS (TOGETHER AND SEPARATELY, 'MATERIALS') ARE BEING PROVIDED 'AS IS.' NVIDIA MAKES NO WARRANTIES, EXPRESSED, IMPLIED, STATUTORY, OR OTHERWISE WITH RESPECT TO THE MATERIALS, AND EXPRESSLY DISCLAIMS ALL IMPLIED WARRANTIES OF NONINFRINGEMENT, MERCHANTABILITY, AND FITNESS FOR A PARTICULAR PURPOSE. TO THE EXTENT NOT PROHIBITED BY LAW, IN NO EVENT WILL NVIDIA BE LIABLE FOR ANY DAMAGES, INCLUDING WITHOUT LIMITATION ANY DIRECT, INDIRECT, SPECIAL, INCIDENTAL, PUNITIVE,  OR CONSEQUENTIAL DAMAGES, HOWEVER CAUSED AND REGARDLESS OF THE THEORY OF LIABILITY, ARISING OUT OF

ANY  USE  OF  THIS  DOCUMENT,  EVEN  IF  NVIDIA  HAS  BEEN  ADVISED  OF  THE  POSSIBILITY  OF  SUCH  DAMAGES. Notwithstanding  any  damages  that  customer  might  incur  for  any  reason  whatsoever,  NVIDIA's  aggregate  and cumulative liability towards customer for the products described herein shall be limited in accordance with the Terms of Sale for the product.

## Trademarks

NVIDIA and the NVIDIA logo are trademarks and/or registered trademarks of NVIDIA Corporation in the U.S. and other countries.  Other  company  and  product  names  may  be  trademarks  of  the  respective  companies  with  which  they  are associated.

© Copyright 2024, NVIDIA. PDF Generated on 11/14/2024