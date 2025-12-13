use aoc_util;
use std::collections::{HashMap, HashSet};

#[derive(Debug, PartialEq, Eq, Hash, Clone, Copy)]
struct Pos(usize, usize);

impl Pos {
    fn step(&mut self) {
        self.1 += 1;
    }
}

fn count_beam_paths(cache: &mut HashMap<Pos, u64>, manifold: &[Vec<char>], start_loc: Pos) -> u64 {
    if let Some(n) = cache.get(&start_loc) {
        return *n;
    }

    let Pos(x, y) = start_loc;
    if y == manifold.len() - 1 {
        cache.insert(start_loc, 1);
        return 1;
    }

    let mut total = 0;
    let c = manifold[y][x];

    if c == '^' {
        // split occurs, check if each new
        // beam is still in the manifold
        if x > 0 {
            total += count_beam_paths(cache, manifold, Pos(x - 1, y));
        }

        if x < manifold[0].len() - 1 {
            total += count_beam_paths(cache, manifold, Pos(x + 1, y));
        }
    } else {
        total += count_beam_paths(cache, manifold, Pos(x, y + 1));
    }

    cache.insert(start_loc, total);
    total
}

fn count_beam_splits(manifold: &[Vec<char>], start_loc: Pos) -> u64 {
    // DFS, essentially
    let mut beams = vec![start_loc];
    let mut visited = HashSet::new();
    let mut splits = 0;

    while let Some(mut beam) = beams.pop() {
        if visited.contains(&beam) {
            continue;
        }

        visited.insert(beam);

        let Pos(x, y) = beam;
        if manifold[y][x] == '^' {
            // split occurs, check if each new
            // beam is still in the manifold
            splits += 1;
            if x > 0 {
                beams.push(Pos(x - 1, y));
            }

            if x < manifold[0].len() - 1 {
                beams.push(Pos(x + 1, y));
            }
        } else {
            // no split, beam continues downward
            beam.step();
            if beam.1 < manifold.len() {
                beams.push(beam);
            }
        }
    }

    splits
}

fn main() {
    //let input_file = "./input_example.txt";
    let input_file = "./input_actual.txt";

    let input: Vec<Vec<char>> = aoc_util::input_to_iter(&input_file)
        .map(|s| s.chars().collect())
        .collect();

    let mut start_x = None;
    for (n, c) in input[0].iter().enumerate() {
        if *c == 'S' {
            start_x = Some(n);
            break;
        }
    }

    let start_loc = Pos(
        start_x.unwrap_or_else(|| {
            eprintln!("Error: no starting location found");
            std::process::exit(1);
        }),
        0usize,
    );

    // part 1
    let splits = count_beam_splits(&input, start_loc);
    println!("{}", splits);

    // part 2
    let mut cache: HashMap<Pos, u64> = HashMap::new();
    let paths = count_beam_paths(&mut cache, &input, start_loc);
    println!("{}", paths);
}
