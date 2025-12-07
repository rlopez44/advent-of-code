use aoc_util;

fn get_id_ranges(input: &mut impl Iterator<Item = String>) -> Vec<(u64, u64)> {
    let mut fresh_items = Vec::new();
    while let Some(line) = input.next()
        && line != ""
    {
        match line
            .split('-')
            .map(|c| match c.parse() {
                Ok(n) => n,
                Err(err) => {
                    eprintln!("Error parsing fresh ID ranges: {}", err);
                    std::process::exit(1);
                }
            })
            .collect::<Vec<u64>>()[..]
        {
            [start, stop] => {
                fresh_items.push((start, stop));
            }
            _ => {
                eprintln!("ID range specified incorrectly: {}", line);
                std::process::exit(1);
            }
        }
    }

    fresh_items
}

fn main() {
    //let input_file = "./input_example.txt";
    let input_file = "./input_actual.txt";

    let mut input = aoc_util::input_to_iter(input_file);

    let fresh_items = get_id_ranges(&mut input);

    let items: Vec<_> = input
        .map(|line| match line.parse::<u64>() {
            Ok(n) => n,
            Err(err) => {
                eprintln!("Error parsing ingredient ID: {}", err);
                std::process::exit(1);
            }
        })
        .collect();

    // part 1
    let mut num_fresh = 0;
    for item in &items {
        for range in &fresh_items {
            let (start, stop) = range;
            if start <= item && item <= stop {
                num_fresh += 1;
                break;
            }
        }
    }
    println!("{:?}", num_fresh);
}
