use aoc_util;
use std::collections::HashMap;

fn main() {
    //let input_file = "./input_example.txt";
    let input_file = "./input_actual.txt";

    let waypoints: HashMap<char, usize> =
        HashMap::from_iter("roygbv".chars().enumerate().map(|(k, c)| (c, k)));

    let npos = waypoints.len();
    let mut curr_pos: usize = 0;
    let mut distance: usize = 0;

    let input = aoc_util::input_to_iter(&input_file).nth(0).unwrap();

    for waypoint in input.chars() {
        let waypoint_pos = waypoints.get(&waypoint).unwrap();

        // calculate distance traveled using a circular list of
        // the characters of "roygbv". This works because the
        // waypoint list is an infinite repetition of these chars
        if *waypoint_pos > curr_pos {
            distance += *waypoint_pos - curr_pos;
        } else {
            distance += npos - curr_pos + *waypoint_pos; // wrap around
        }

        curr_pos = *waypoint_pos;
    }

    println!("{}", distance);
}
