#include <iostream>
#include <fstream>
#include <vector>

using namespace std;

int main() {

  // declare variables
  double m, k, x, pre_x, aft_x, v, t_max, dt , t, a  ;
  vector<double> t_list, x_list, v_list;


  // simulation time and timestep
  t_max = 100;
  dt = 0.01;


  // mass, spring constant, initial position and velocity
  m = 1;
  k = 1;
  x = 0;
  v = 1;
  pre_x = x - v * dt;
  a = -k * x / m;
  aft_x = 2 * x - pre_x + a * pow(dt , 2) ;





  // Verlet integration
  for (t = 0; t <= t_max; t = t + dt) {

    // append current state to trajectories
    t_list.push_back(t);
    x_list.push_back(x);
    v_list.push_back(v);

    // calculate new position and velocity
    pre_x = x;
    x = aft_x;
    a = -k * x / m;
    aft_x = 2 * x - pre_x + a * pow(dt, 2);
    v = (aft_x - pre_x) / (2 * dt); 

  }

  // Write the trajectories to file
  ofstream fout;
  fout.open("trajectories.txt");
  if (fout) { // file opened successfully
    for (int i = 0; i < t_list.size(); i = i + 1) {
      fout << t_list[i] << ' ' << x_list[i] << ' ' << v_list[i] << endl;
    }
  } else { // file did not open successfully
    cout << "Could not open trajectory file for writing" << endl;
  }

}
