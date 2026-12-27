# 🅼🅰🅿 🅽🅰🆅🅸🅶🅰🆃🅸🅾🅽

## 1. About This Project

장소를 검색해 지도에 표시하고, 여러 장소 사이의 최단거리 경로를 지도에서 확인하는 프로젝트입니다.

## 2. Features

- 장소를 입력해 지도에서 찾기
- 여러 장소 사이의 최단거리 경로와 장소 표시

## 3. Technologies Used

- Python 3
- Streamlit: 웹 앱 UI 구성 및 실행
- Geopy (Nominatim): 장소명 -> 위도/경도 변환(지오코딩)
- Folium: 지도 생성, 마커 표시, 경로(Polyline) 시각화
- streamlit-folium: Folium 지도를 Streamlit 화면에 렌더링
- Pandas: 단일 위치 데이터프레임 생성 후 지도 표시(`st.map`)

## 4. How to Run

### `app_map_find.py`

- 지도에서 원하는 장소를 텍스트로 입력합니다.
- 검색 버튼을 누르면 해당 장소가 지도에 표시됩니다.

### `app_map_nav.py`

- 원하는 장소들을 텍스트창에 입력합니다.
- 지도 생성 버튼을 누르면 장소들과 장소 사이의 최단 경로가 지도에 표시됩니다.

## 5. Screenshots

### Map Find

<img width="671" height="726" alt="image" src="https://github.com/user-attachments/assets/e6f6be72-dc19-4000-a287-dc7f5a9b475a" />
<img width="653" height="696" alt="image" src="https://github.com/user-attachments/assets/31ae7eba-c06f-4c94-84fd-f42f2654c7b7" />

### Map Navigation

<img width="800" height="776" alt="map-ezgif com-optimize (1)" src="https://github.com/user-attachments/assets/2d3148ce-da7e-4b6a-8057-b48a73a950da" />
