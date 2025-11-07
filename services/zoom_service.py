import requests
import re
import base64
import tempfile
import os
from typing import Optional, List, Dict
from datetime import datetime, timedelta

class ZoomService:
    def __init__(self):
        self.account_id = None
        self.client_id = None
        self.client_secret = None
        self.access_token = None
        self.token_expiry = None
    
    def configure(self, account_id: str, client_id: str, client_secret: str):
        """Configure Zoom API credentials"""
        self.account_id = account_id
        self.client_id = client_id
        self.client_secret = client_secret
        self.access_token = None
    
    def _get_access_token(self) -> str:
        """Get OAuth access token for Zoom API"""
        if self.access_token and self.token_expiry and datetime.now() < self.token_expiry:
            return self.access_token
        
        url = f"https://zoom.us/oauth/token?grant_type=account_credentials&account_id={self.account_id}"
        
        credentials = f"{self.client_id}:{self.client_secret}"
        encoded_credentials = base64.b64encode(credentials.encode()).decode()
        
        headers = {
            "Authorization": f"Basic {encoded_credentials}",
            "Content-Type": "application/x-www-form-urlencoded"
        }
        
        response = requests.post(url, headers=headers)
        response.raise_for_status()
        
        data = response.json()
        self.access_token = data["access_token"]
        self.token_expiry = datetime.now() + timedelta(seconds=data["expires_in"] - 60)
        
        return self.access_token
    
    def extract_meeting_id(self, zoom_link: str) -> str:
        """Extract meeting ID from Zoom link or return as-is if already an ID"""
        # Try to extract from URL
        patterns = [
            r'/rec/share/([^/?]+)',
            r'/rec/play/([^/?]+)',
            r'meetingId=([^&]+)',
            r'/j/(\d+)',
            r'/(\d{9,11})'
        ]
        
        for pattern in patterns:
            match = re.search(pattern, zoom_link)
            if match:
                return match.group(1)
        
        # If no pattern matches, assume it's already a meeting ID
        return zoom_link.strip()
    
    def get_meeting_data(self, meeting_id: str) -> Dict:
        """Get meeting metadata"""
        token = self._get_access_token()
        
        url = f"https://api.zoom.us/v2/meetings/{meeting_id}"
        headers = {"Authorization": f"Bearer {token}"}
        
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        
        return response.json()
    
    def get_attendees(self, meeting_id: str) -> List[str]:
        """Get list of meeting attendees"""
        try:
            token = self._get_access_token()
            
            url = f"https://api.zoom.us/v2/report/meetings/{meeting_id}/participants"
            headers = {"Authorization": f"Bearer {token}"}
            
            response = requests.get(url, headers=headers)
            
            if response.status_code == 200:
                data = response.json()
                return [p.get("name", "Unknown") for p in data.get("participants", [])]
            else:
                return []
        except:
            return []
    
    def get_transcript(self, meeting_id: str) -> Optional[str]:
        """Get meeting transcript if available"""
        try:
            token = self._get_access_token()
            
            # Get recording files
            url = f"https://api.zoom.us/v2/meetings/{meeting_id}/recordings"
            headers = {"Authorization": f"Bearer {token}"}
            
            response = requests.get(url, headers=headers)
            
            if response.status_code == 200:
                data = response.json()
                recording_files = data.get("recording_files", [])
                
                # Look for transcript files
                for file in recording_files:
                    file_type = file.get("file_type", "")
                    if file_type in ["TRANSCRIPT", "CHAT"]:
                        download_url = file.get("download_url")
                        if download_url:
                            # Download transcript
                            transcript_response = requests.get(
                                download_url,
                                headers=headers
                            )
                            if transcript_response.status_code == 200:
                                return transcript_response.text
            
            return None
        except:
            return None
    
    def download_recording(self, meeting_id: str) -> Optional[str]:
        """Download meeting recording for transcription"""
        try:
            token = self._get_access_token()
            
            url = f"https://api.zoom.us/v2/meetings/{meeting_id}/recordings"
            headers = {"Authorization": f"Bearer {token}"}
            
            response = requests.get(url, headers=headers)
            response.raise_for_status()
            
            data = response.json()
            recording_files = data.get("recording_files", [])
            
            # Look for audio/video files
            for file in recording_files:
                file_type = file.get("file_type", "")
                if file_type in ["MP4", "M4A"]:
                    download_url = file.get("download_url")
                    if download_url:
                        # Download file
                        file_response = requests.get(
                            download_url,
                            headers=headers,
                            stream=True
                        )
                        
                        if file_response.status_code == 200:
                            # Save to temp file
                            suffix = ".mp4" if file_type == "MP4" else ".m4a"
                            with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
                                for chunk in file_response.iter_content(chunk_size=8192):
                                    tmp.write(chunk)
                                return tmp.name
            
            return None
        except Exception as e:
            raise Exception(f"Failed to download recording: {str(e)}")
