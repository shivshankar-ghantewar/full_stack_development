import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
// import './index.css'
// import 'bootstrap/dist/css/bootstrap.min.css'
import Student from './learning/props'
import Ways_to_add_css from './learning/Ways_to_add_css'
import Events from './learning/Events'
import Usestate_hook from './learning/Usestate_hook'
import Map from './learning/Map'
import Filter_Ex from './learning/Filter_Ex'
import Useeffect from './learning/Useeffect'
import Fetch_data from './learning/Fetch_data'
import Form_handling from './learning/Form_handling'




createRoot(document.getElementById('root')).render(
  <StrictMode>
    <Form_handling/>
  </StrictMode>
)
