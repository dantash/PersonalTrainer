import React from 'react';
import { BrowserRouter as Router, Route, Switch } from 'react-router-dom';
import HomeScreen from './screens/HomeScreen';
import ProfileScreen from './screens/ProfileScreen';
import WorkoutPlanScreen from './screens/WorkoutPlanScreen';

const App: React.FC = () => {
  return (
    <Router>
      <Switch>
        <Route path="/" exact component={HomeScreen} />
        <Route path="/profile" component={ProfileScreen} />
        <Route path="/workout-plan" component={WorkoutPlanScreen} />
      </Switch>
    </Router>
  );
};

export default App;