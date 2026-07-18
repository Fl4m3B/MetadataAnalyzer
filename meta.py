import argparse
import os
import subprocess

RED = "\033[31m"    #For terminal formatting
GREEN = "\033[32m"  #For terminal formatting
BLUE = "\033[34m"	#For terminal formatting
RESET = "\033[0m"   #For terminal formatting


#Require argument: directory
parser = argparse.ArgumentParser( description = "Metadata Script" )
parser.add_argument( "meta_files", help = "Directory containing files for analysis" )

args = parser.parse_args()
dir = args.meta_files
files = os.listdir( dir )
os.chdir( dir )

#Print Banner
os.system( 'clear' )
print( RED + "Metadata Script" + RESET + "\n" )

#Print Directory to be analyzed
print( GREEN + "Directory for analysis: " + RESET + dir + "\n" ) 


#List files in directory to be analyzed
print( GREEN + "FILES TO BE ANALYZED" + RESET )
for file in files:
	print( "\t- " + file )


#Extract Metadata from files
print( "\n"+ GREEN + "METADATA OF FILES IN " + dir + RESET + "\n" )
for file in files:
	print( BLUE + "Meatadata of File " + file + RESET )
	subprocess.run( ['exiftool', file] )
	print( "\n" )